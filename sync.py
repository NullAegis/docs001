"""Refresh the linked guide and optionally build a local Chinese Markdown book."""

import argparse
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json
from html.parser import HTMLParser
from pathlib import Path
import re
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent
BASE = "https://learn.chatgpt.com/zh-Hans/docs/"
MARKER = "<!-- outline -->"
ORIGIN = "https://learn.chatgpt.com"
DOCS = ORIGIN + "/docs"


def fetch(url, mime):
    request = Request(url, headers={"User-Agent": "docs001-reader/0.1"})
    for attempt in range(3):
        try:
            with urlopen(request, timeout=25) as response:
                if response.headers.get_content_type() != mime:
                    raise ValueError(f"Unexpected content type for {url}")
                return response.read().decode("utf-8")
        except (URLError, TimeoutError) as exc:
            if attempt == 2 or (isinstance(exc, HTTPError) and exc.code < 500):
                raise
            time.sleep(2 ** attempt)


class Outline(HTMLParser):
    """Collect actual section anchors, excluding the site's navigation."""

    def __init__(self):
        super().__init__()
        self.article_depth = 0
        self.anchor = None
        self.links = {}

    def handle_starttag(self, tag, attrs):
        ident = dict(attrs).get("id")
        if tag == "article" and (ident == "mainContent" or self.article_depth):
            self.article_depth += 1
        if self.article_depth and tag == "h2" and ident and ident != "codex-surface-footer-title":
            self.anchor = ident
            self.label = []

    def handle_data(self, data):
        if self.anchor:
            self.label.append(data)

    def handle_endtag(self, tag):
        if tag == "article" and self.article_depth:
            self.article_depth -= 1
        if tag == "h2" and self.anchor:
            label = " ".join("".join(self.label).split())
            if label:
                self.links[self.anchor] = label
            self.anchor = None


def outline(url):
    parser = Outline()
    parser.feed(fetch(url, "text/html"))
    parser.close()
    if not parser.links:
        raise ValueError(f"No article headings in {url}")
    return "\n".join(f"- [{label}]({url}#{quote(anchor)})"
                     for anchor, label in parser.links.items())


def file_tree(match):
    # These particular FileTree components use object literals with unquoted keys.
    # Decode data only. Never evaluate downloaded JS or MDX.
    data = re.sub(r'([{,]\s*)(\w+):', r'\1"\2":', match[1])
    data = re.sub(r",\s*([}\]])", r"\1", data)

    def lines(nodes, indent=""):
        for node in nodes:
            comment = "  # " + node["comment"] if node.get("comment") else ""
            yield indent + node["name"] + comment
            yield from lines(node.get("children", []), indent + "    ")

    return "```text\n" + "\n".join(lines(json.loads(data))) + "\n```"


def clean(text, url, local):
    if not text.startswith("# ") or len(text) < 300:
        raise ValueError(f"Missing Markdown body at {url}")
    # Only alter prose. Examples in fenced code blocks must remain verbatim.
    parts = re.split(r"(^[ \t]*```[^\n]*\n.*?^[ \t]*```[ \t]*$)", text, flags=re.M | re.S)
    for i in range(0, len(parts), 2):
        s = re.sub(r"^> For the complete documentation index,.*$", "", parts[i], flags=re.M)
        s = re.sub(r"<FileTree\b[^>]*?tree=\{(\[.*?\])\}\s*/>", file_tree, s, flags=re.S)
        s = re.sub(r'<ToggleSection title="([^"]+)"[^>]*>', r"**\1**", s)
        s = re.sub(r'<ContentModeSwitch [^>]*?ids?="([^"]+)"[^>]*>', r"**\1**", s)
        s = re.sub(r"</?(?:WorkflowSteps|section)\b[^>]*>|</(?:ToggleSection|ContentModeSwitch)>", "", s)
        s = re.sub(r"^(\d+\.)[ \t]*\n(?=\S)", r"\1 ", s, flags=re.M)
        # Original fragment IDs may differ from GitHub's generated heading slugs.
        s = s.replace("](#", f"]({url}#")
        s = re.sub(r"\]\((https://learn\.chatgpt\.com/zh-Hans/docs/[-\w/]+)\)",
                   lambda m: "](" + local[m[1]] + ")" if m[1] in local else m[0], s)
        if re.search(r"^</?[A-Z]\w+", s, re.M):
            raise ValueError(f"Unrecognized component in {url}")
        parts[i] = re.sub(r"\n{3,}", "\n\n", s)
    return "".join(parts).strip()


def discover():
    index = fetch(DOCS + "/llms.txt", "text/plain")
    paths = set()
    for url in re.findall(r"\]\((https://learn\.chatgpt\.com/docs[^)]*)\)", index):
        path, _, query = url.partition("?")
        if path.endswith(".md"):
            page = path if path.endswith("/codex-manual.md") else path[:-3]
            paths.add(page + ("?" + query if query else ""))

    def locations(url):
        root = ElementTree.fromstring(fetch(url, "application/xml"))
        return {node.text for node in root.findall("./*/{*}loc") if node.text}

    mapped = set()
    for sitemap in locations(ORIGIN + "/sitemap-index.xml"):
        if sitemap.startswith(ORIGIN + "/chatgpt-sitemap-"):
            mapped.update(locations(sitemap))
    mapped = {u for u in mapped if u == DOCS or u.startswith(DOCS + "/")}
    if len(paths) < 150 or len(mapped) < 150:
        raise ValueError("Incomplete official index or sitemap")
    # The sitemap currently also lists a stale 404. Reconsider if added to llms.txt.
    mapped.discard(DOCS + "/screenshot-review")
    return {u for u in paths | mapped
            if re.fullmatch(r"https://learn\.chatgpt\.com/docs(?:/[-\w./]+)?(?:\?surface=\w+)?", u)}


def catalog(pages):
    current = (ROOT / "CATALOG.md").read_text(encoding="utf-8")
    marker = '<a name="updates"></a>'
    curated = current.partition(marker)[0].rstrip()
    known = set(re.findall(r"^- \[.*?\]\((https://learn\.chatgpt\.com/docs[^)]*)\)", curated, re.M))

    def listing(urls):
        return "\n".join(f"- [{u.removeprefix(DOCS + '/')}]({u})" for u in sorted(urls)) or "暂无。"

    return (f"{curated}\n\n{marker}\n\n## 新发现与待核对\n\n"
            f"### 新发现，等待归卷\n\n{listing(pages - known)}\n\n"
            f"### 当前清单未收录，保留原链接待核对\n\n{listing(known - pages)}\n")


def digest(text):
    return sha256(text.encode()).hexdigest()


def build(include_book):
    pages = discover()
    combined = fetch(DOCS + "/llms-full.txt", "text/plain")
    if len(combined) < 100_000:
        raise ValueError("Incomplete combined Markdown export")
    hashes = {"llms-full.txt": digest(combined), "index": digest("\n".join(sorted(pages)))}
    chapters = []
    for path in sorted((ROOT / "guide").glob("[0-9][0-9].md")):
        intro, marker, _ = path.read_text(encoding="utf-8").partition(MARKER)
        if not marker:
            raise ValueError(f"Missing {MARKER} in {path}")
        slug = re.search(r"\[官方中文\]\(" + re.escape(BASE) + r"([-\w/]+)\)", intro)[1]
        chapters.append((path, intro.rstrip(), BASE + slug))
    if not chapters:
        raise ValueError("No guides found")

    local = {url: path.name for path, _, url in chapters}
    titles = [intro.splitlines()[0].removeprefix("# ") for _, intro, _ in chapters]
    updates = {ROOT / "CATALOG.md": catalog(pages)}
    sections = 0
    for i, (path, intro, url) in enumerate(chapters):
        print(f"{titles[i]}  {url}", flush=True)
        nav = []
        if i:
            nav.append(f"[← {titles[i-1]}]({chapters[i-1][0].name})")
        nav.append("[目录](../README.md)")
        if i + 1 < len(chapters):
            nav.append(f"[{titles[i+1]} →]({chapters[i+1][0].name})")
        footer = "\n\n---\n\n" + " · ".join(nav) + "\n"
        links = outline(url)
        sections += len(links.splitlines())
        updates[path] = f"{intro}\n\n{MARKER}\n\n## 跳到官方原文\n\n{links}{footer}"
        raw = fetch(url + ".md", "text/markdown")
        hashes[url] = digest(raw)
        if include_book:
            body = clean(raw, url, local)
            heading, _, rest = body.partition("\n")
            source = f"[本地目录](README.md) · [官方原文]({url})"
            updates[ROOT / "book" / path.name] = (
                f"{heading}\n\n{source}\n\n{rest.strip()}" + footer.replace("../README", "README")
            )
        time.sleep(0.3)

    state_path = ROOT / "state.json"
    previous = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {}
    today = datetime.now(timezone(timedelta(hours=8))).date().isoformat()
    changed = today if hashes != previous.get("sha256") else previous["observed_change"]
    state = {"observed_change": changed, "sha256": hashes}
    updates[state_path] = json.dumps(state, indent=2, sort_keys=True) + "\n"
    stats = (f"**{len(pages)}** 个官方入口 · **{len(chapters)}** 篇导读 · "
             f"**{sections}** 个小节直达链接 · 最近检测到内容变化 **{changed}**")
    print(stats)
    readme = ROOT / "README.md"
    updates[readme], count = re.subn(r"<!-- stats -->.*?<!-- /stats -->",
                                     f"<!-- stats -->\n{stats}\n<!-- /stats -->",
                                     readme.read_text(encoding="utf-8"), flags=re.S)
    if count != 1:
        raise ValueError("Missing or duplicated README stats section")
    if include_book:
        index = [f"- [{titles[i]}]({item[0].name})" for i, item in enumerate(chapters)]
        updates[ROOT / "book" / "README.md"] = "# Codex 中文选读\n\n" + "\n".join(index) + "\n"
    # Only write after all downloads and conversions have succeeded.
    for path, content in updates.items():
        path.parent.mkdir(exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")
    print(f"Updated {len(updates)} files.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--book", action="store_true", help="Also save full chapters to book/ locally")
    build(cli.parse_args().book)
