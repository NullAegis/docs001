"""Build the whole /docs library. Network I/O runs on the Actions runner."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
import time
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, unquote, urljoin, urlsplit
from urllib.request import Request, urlopen
from xml.etree import ElementTree

from render import render

ROOT = Path(__file__).resolve().parent
ORIGIN = "https://learn.chatgpt.com"
DOCS = ORIGIN + "/docs"
FENCES = re.compile(r"(^[ \t]*(?:~{3,}|```+)[^\n]*\n.*?^[ \t]*(?:~{3,}|```+)[ \t]*$)", re.M | re.S)
LINK = re.compile(r"(!?)\[([^\]\n]*)\]\(<?([^\s<>()]+)>?(?:\s+\"[^\"]*\")?\)")
POOL = 5


def fetch(url, binary=False):
    for attempt in range(3):
        try:
            time.sleep(0.18)
            request = Request(url, headers={"User-Agent": "docs001-reader/1.0"})
            with urlopen(request, timeout=35) as response:
                data = response.read(24_000_001)
                if len(data) > 24_000_000:
                    raise ValueError("Oversized response")
                if binary:
                    return data, response.headers.get_content_type()
                return data.decode("utf-8-sig").replace("\r\n", "\n")
        except (URLError, TimeoutError) as exc:
            if isinstance(exc, HTTPError) and exc.code < 500 and exc.code != 429:
                raise
            if attempt == 2:
                raise
            time.sleep(2 ** (attempt + 1))


def normalize(url):
    u = urlsplit(url)
    if u.hostname != "learn.chatgpt.com":
        return None
    path = u.path.removeprefix("/zh-Hans").rstrip("/").removesuffix(".md")
    if not re.fullmatch(r"/docs(?:/[a-zA-Z0-9_-][a-zA-Z0-9_.-]*)*", path):
        return None
    key = path[6:] or "/"
    surface = parse_qs(u.query).get("surface", [""])[0]
    if surface in {"cli", "ide", "app", "web"}:
        key += "?surface=" + surface
    return key


def url_for(key, locale="zh", markdown=False):
    slug, _, query = key.partition("?")
    path = "/docs" + ("/" + slug if slug != "/" else "")
    suffix = ".md" if markdown or slug == "codex-manual" else ""
    return ORIGIN + ("/zh-Hans" if locale == "zh" else "") + path + suffix + ("?" + query if query else "")


def discover():
    index = fetch(DOCS + "/llms.txt")
    pages = {}
    for title, url in re.findall(r"^- \[(.+?)\]\((https://learn\.chatgpt\.com/docs[^)]*)\)", index, re.M):
        key = normalize(url)
        if key and key != "llms-full.txt":
            pages.setdefault(key, title)

    def locations(url):
        root = ElementTree.fromstring(fetch(url))
        return {node.text for node in root.findall("./*/{*}loc") if node.text}

    mapped = set()
    for sitemap in locations(ORIGIN + "/sitemap-index.xml"):
        if sitemap.startswith(ORIGIN + "/"):
            mapped.update(filter(None, map(normalize, locations(sitemap))))
    if len(pages) < 150 or len(mapped) < 150:
        raise ValueError("Incomplete official index or sitemap")
    for key in sorted(mapped):
        pages.setdefault(key, key.replace("-", " "))
    return pages


def topics():
    groups = {}
    titles = {}
    for line in (ROOT / "topics.tsv").read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            volume = line[2:]
            groups[volume] = {}
        elif line.startswith("## "):
            group = line[3:]
            groups[volume][group] = []
        elif "\t" in line:
            key, title = line.split("\t")
            key = key.removesuffix(".md")
            assert normalize(url_for(key)) == key and key not in titles, key
            titles[key] = title
            groups[volume][group].append(key)
    return groups, titles


def prose(text, transform):
    parts = FENCES.split(text)
    for i in range(0, len(parts), 2):
        parts[i] = transform(parts[i])
    return "".join(parts)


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


def clean(s):
    s = re.sub(r"^> For the complete documentation index,.*$", "", s, flags=re.M)
    s = re.sub(r"<FileTree\b[^>]*?tree=\{(\[.*?\])\}\s*/>", file_tree, s, flags=re.S)
    s = re.sub(r'<ToggleSection title="([^"]+)"[^>]*>', r"**\1**", s)
    s = re.sub(r'<ContentModeSwitch [^>]*?ids?="([^"]+)"[^>]*>', r"**\1**", s)
    s = re.sub(r"</?(?:WorkflowSteps|section)\b[^>]*>|</(?:ToggleSection|ContentModeSwitch)>", "", s)
    s = re.sub(r"^\{/\*.*?\*/\}", "", s, flags=re.M)
    s = re.sub(r"^(\d+\.)[ \t]*\n(?=\S)", r"\1 ", s, flags=re.M)
    s = re.sub(r"^[ \t]+$", "", s, flags=re.M)
    if re.search(r"^\s*</?[A-Z][a-zA-Z0-9]+(?:\s|/?>)", s, re.M):
        raise ValueError("MDX component")
    return re.sub(r"\n{3,}", "\n\n", s)


def download(key):
    errors = []
    for lang in ("zh", "en"):
        for kind in ("md", "html"):
            if (key in {"/", "changelog"} and kind == "md") or (key == "codex-manual" and kind == "html"):
                continue
            try:
                raw = fetch(url_for(key, lang, kind == "md"))
                if kind == "html":
                    body = render(raw)
                else:
                    if re.match(r"\s*(?:<!doctype|<html)", raw, re.I):
                        raise ValueError("Unexpected HTML")
                    raw = re.sub(r"\A---\n.*?\n---\n", "", raw, count=1, flags=re.S)
                    body = prose(raw, clean).strip()
                if len(body) < 75 or body.startswith(("# Page not found", "# 404", "Not found")):
                    raise ValueError("Empty page")
                if lang == "zh" and not re.search(r"[\u4e00-\u9fff]", body):
                    lang = "en"
                print(f"{lang}/{kind} {key} {len(body)}", flush=True)
                return body, {"language": lang, "format": kind, "source": url_for(key, lang)}
            except Exception as exc:
                errors.append(f"{lang}/{kind} {str(exc)[:100]}")
    print(f"MISSING {key} {errors}", flush=True)
    return "", {"error": " / ".join(errors)}


def filename(key):
    return "docs/" + ("_home" if key == "/" else key.replace("?surface=", "--")) + ".md"


def chunks(text, limit=260_000):
    """Leave code blocks intact and split long references for the GitHub renderer."""
    out, size, current = [], 0, []
    for i, part in enumerate(FENCES.split(text)):
        for block in ([part] if i % 2 else re.split(r"(?<=\n)(?=##? )", part)):
            if not block:
                continue
            if size >= limit and block.startswith("#"):
                out.append("".join(current).strip())
                current, size = [], 0
            current.append(block)
            size += len(block.encode())
    if current:
        out.append("".join(current).strip())
    return out


def relative(current, dest):
    return posixpath.relpath(dest, posixpath.dirname(current) or ".")


def image_url(href, source):
    url = urljoin(source, href)
    u = urlsplit(url)
    if u.scheme == "https" and u.hostname in {"learn.chatgpt.com", "developers.openai.com",
                                             "cdn.openai.com", "images.ctfassets.net", "openai.com"}:
        return url


def static_svg(data):
    """Permit simple image files only. Skip executable or externally linked SVG."""
    if b"<!ENTITY" in data.upper():
        return False
    root = ElementTree.fromstring(data)
    if root.tag.rsplit("}", 1)[-1] != "svg":
        return False
    for node in root.iter():
        if node.tag.rsplit("}", 1)[-1].lower() in {"script", "foreignobject", "iframe", "embed"}:
            return False
        for attr, value in node.attrib.items():
            name = attr.rsplit("}", 1)[-1].lower()
            if name.startswith("on") or (name in ("href", "src") and not value.startswith("#")):
                return False
    return True


def download_image(url):
    try:
        data, mime = fetch(url, True)
        ext = {"image/webp": ".webp", "image/png": ".png", "image/jpeg": ".jpg",
               "image/gif": ".gif", "image/avif": ".avif"}.get(mime)
        if mime == "image/svg+xml" and static_svg(data):
            ext = ".svg"
        if ext and data:
            name = "docs/images/" + sha256(data).hexdigest()[:24] + ext
            path = ROOT / name
            path.parent.mkdir(parents=True, exist_ok=True)
            if not path.exists():
                path.write_bytes(data)
            return name
    except Exception as exc:
        print(f"Image unavailable: {str(exc)[:120]}")
    return None


def index_headings(parts, names):
    anchors, toc, result = {}, [], []
    for part, name in zip(parts, names):
        for label in re.findall(r'<a (?:id|name)="([-\w]+)"', part):
            anchors.setdefault(label, (name, label))
        def heading(match):
            label = LINK.sub(r"\2", match[2].strip()).replace("[", "【").replace("]", "】")
            token = re.sub(r"[^\w -]", "", label.lower()).replace(" ", "-")
            anchor = "section-" + str(len(anchors) + 1)
            if token in anchors:
                token += "-" + str(len(anchors))
            anchors[token] = (name, anchor)
            if match[1] == "##":
                toc.append((label, name, anchor))
            return f'<a name="{anchor}"></a>\n\n{match[0]}'

        result.append(prose(part, lambda s: re.sub(r"^(#{2,5}) (.+)$", heading, s, flags=re.M)))
    return result, anchors, toc


def rewrite(s, current, source, files, anchors, pictures):
    def replace(m):
        image, label, href = m.groups()
        url = urljoin(source, href)
        if image:
            target = pictures.get(url)
            return f"![{label}]({relative(current, target) if target else url})"
        key = normalize(url)
        if key not in files and key:
            key = key.partition("?")[0]
        if key == "developer-commands" and key not in files:
            key = "developer-commands?surface=cli"
        if key not in files:
            if key and key.endswith("/index") and key[:-6] in files:
                key = key[:-6]
            elif key and key.endswith((".json", ".yml", ".yaml")) and (ROOT / "docs" / key).is_file():
                return f"[{label}]({relative(current, 'docs/' + key)})"
            else:
                return f"[{label}]({url})" if not urlsplit(href).scheme else m[0]
        target = files[key][0]
        fragment = unquote(urlsplit(url).fragment)
        address = anchors.get(key, {}).get(fragment)
        if address:
            target = address[0] + "#" + address[1]

        return f"[{label}]({relative(current, target)})"

    return LINK.sub(replace, s)


def save(path, text):
    out = ROOT / path
    out.parent.mkdir(exist_ok=True, parents=True)
    out.write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")


def build():
    official = discover()
    groups, titles = topics()
    for key in sorted(official):
        if key not in titles:
            groups.setdefault("新增文档", {}).setdefault("待归卷", []).append(key)
            titles[key] = official[key]
    keys = list(titles)
    print(f"Discovered {len(official)} pages. Processing {len(keys)} entries.", flush=True)
    previous = json.loads((ROOT / "state.json").read_text(encoding="utf-8")).get("pages", {})
    texts, meta, files, anchors, outlines, missing, stale = {}, {}, {}, {}, {}, {}, []
    urls = set()
    with ThreadPoolExecutor(max_workers=POOL) as pool:
        batch = keys.copy()
        extras = set()
        downloads = set()
        while batch:
            found = {}
            for key, (body, record) in zip(batch, pool.map(download, batch)):
                if not body:
                    old = previous.get(key)
                    if old and all((ROOT / f).exists() for f in old["files"]):
                        files[key] = old["files"]
                        meta[key] = old
                        stale.append(key)
                    else:
                        missing[key] = record["error"]
                    continue
                parts = chunks(body)
                first = filename(key)
                names = [first] + [first[:-3] + f"--part-{n}.md" for n in range(2, len(parts)+1)]
                texts[key], anchors[key], outlines[key] = index_headings(parts, names)
                files[key] = names
                meta[key] = dict(record, files=names, sha256=sha256(body.encode()).hexdigest())
                for m in LINK.finditer(body):
                    if m[1]:
                        url = image_url(m[3], record["source"])
                        if url:
                            urls.add(url)
                for block in FENCES.split(body)[::2]:
                    for image, label, href in LINK.findall(block):
                        if image:
                            continue
                        other = normalize(urljoin(record["source"], href))
                        if not other or other in titles:
                            continue
                        other = other.partition("?")[0]
                        if other in titles or other in {"developer-commands", "llms.txt", "llms-full.txt"}:
                            continue
                        if other.endswith((".json", ".yaml", ".yml")):
                            downloads.add(other)
                        elif re.fullmatch(r"[-\w/]+", other):
                            found.setdefault(other, label.strip() or other)
            batch = sorted(found)
            for other in batch:
                titles[other] = found[other].replace("[", "【").replace("]", "】")
                groups.setdefault("站内补充", {}).setdefault("从正文链接发现", []).append(other)
            extras.update(batch)
            if len(extras) > 150:
                raise ValueError("Unexpectedly many new references")
            keys.extend(batch)
        for key in sorted(downloads):
            try:
                data = fetch(DOCS + "/" + key)
                if key.endswith(".json"):
                    json.loads(data)
                elif data.lstrip().startswith("<"):
                    raise ValueError("Expected a YAML file")
                save("docs/" + key, data)
            except Exception as exc:
                print(f"Supplemental file unavailable: {key} {str(exc)[:120]}")
        if len(texts) < len(keys) * 0.8:
            raise RuntimeError("Too many incomplete pages. Keeping previous edition.")
        print(f"Collected {len(texts)} articles. Downloading {len(urls)} illustrations.", flush=True)
        pictures = dict(zip(sorted(urls), pool.map(download_image, sorted(urls))))

    order = [key for key in keys if key in files]
    all_names = [(key, f) for key in order for f in files[key]]
    if len(set(f.lower() for _, f in all_names)) != len(all_names):
        raise ValueError("Duplicate chapter filenames")
    for i, (key, name) in enumerate(all_names):
        if key in stale:
            continue
        part = files[key].index(name)
        source = meta[key]["source"]
        raw = texts[key][part]
        if raw.startswith("# "):
            raw = raw.partition("\n")[2].lstrip()
        raw = prose(raw, lambda s: rewrite(s, name, source, files, anchors, pictures))
        section = f"（{part+1}/{len(files[key])}）" if len(files[key]) > 1 else ""
        nav = [f"[全书目录]({relative(name, 'CATALOG.md')})"]
        for j, direction in ((i-1, "上一章"), (i+1, "下一章")):
            if 0 <= j < len(all_names):
                other, dest = all_names[j]
                nav.append(f"[{direction} · {titles[other]}]({relative(name, dest)})")
        navigation = " · ".join(nav)
        toc = [f"- [{label}](#{anchor})" for label, file, anchor in outlines[key] if file == name]
        outline = ""
        if toc:
            outline = "<details>\n<summary>本章目录</summary>\n\n" + "\n".join(toc) + "\n\n</details>\n\n"
        lang = "中文" if meta[key]["language"] == "zh" else "英文"
        save(name, f"# {titles[key]}{section}\n\n{navigation}\n\n{outline}{raw}\n\n---\n\n"
                   f"{navigation}\n\n[OpenAI · {lang}来源]({source})")

    volumes, contents = [], ["# ChatGPT 与 Codex 全书目录", "[返回首页](README.md) · [同步报告](REPORT.md)"]
    for i, (volume, sections) in enumerate(groups.items(), 1):
        count = sum(key in files for group in sections.values() for key in group)
        if not count:
            continue
        volumes.append(f"{i}. [{volume}](CATALOG.md#vol-{i}) · {count} 篇")
        contents.extend([f'<a name="vol-{i}"></a>', f"## {i:02d}　{volume}"])
        for title, group in sections.items():
            entries = []
            for key in group:
                if key not in files:
                    continue
                mark = " · 英文" if meta[key]["language"] == "en" else ""
                entries.append(f"- [{titles[key]}]({files[key][0]}){mark}")
            if entries:
                contents.extend([f"### {title}", "\n".join(entries)])
        contents.append("[返回首页](README.md)")
    save("CATALOG.md", "\n\n".join(contents))

    guides = []
    for path in sorted((ROOT / "guide").glob("*.md")):
        intro = path.read_text(encoding="utf-8").partition("<!-- outline -->")[0].rstrip()
        key = normalize(re.search(r"\[官方中文\]\(([^)]+)\)", intro)[1])
        if key not in files:
            continue
        title = titles[key]
        guides.append(f"- [{title}]({files[key][0]}) · [导读](guide/{path.name})")
        links = [f"- [{t}](../{dest}#{a})" for t, dest, a in outlines.get(key, [])]
        save("guide/" + path.name,
             f"{intro}\n\n<!-- outline -->\n\n## [阅读本文](../{files[key][0]})\n\n" + "\n".join(links))

    zh = sum(info["language"] == "zh" for info in meta.values())
    stats = f"**{len(files)} 篇正文** · {zh} 篇中文 · {len(files)-zh} 篇英文 · {len(set(pictures.values()) - {None})} 张配图"
    print(stats, flush=True)
    parts = ["# ChatGPT 与 Codex 中文手册", stats,
             f"[从第一篇开始]({files[order[0]][0]})　·　[展开全书目录](CATALOG.md)　·　[同步报告](REPORT.md)",
             "## 分卷阅读", "\n".join(volumes),
             "每篇文章都可在 GitHub 内阅读。用正文顶部或底部的导航连续翻章，也可以下载仓库，打开 CATALOG.md 离线查阅。",
             "## Codex 选读与练习", "\n".join(guides),
             "## 更新方式",
             "[GitHub Actions](https://github.com/NullAegis/docs001/actions/workflows/sync.yml) 每天北京时间 04:37 计划运行。"
             "自动合并官方索引和站点地图，优先收录简体中文，缺少译文时收录英文。新文章自动加入目录。",
             "本手册为非官方整理。正文与配图来自 OpenAI，各篇末尾保留原始出处。交互控件转为静态内容，外部服务与视频需联网使用。"]
    save("README.md", "\n\n".join(parts))
    report = ["# 同步报告", "[首页](README.md) · [全书目录](CATALOG.md) · [逐篇来源和文件清单](state.json)",
              stats, f"清单发现 {len(official)} 个地址，正文补充发现 {len(extras)} 个地址。尝试 {len(keys)} 个，成功获取 {len(texts)} 篇，保留旧版 {len(stale)} 篇，未收录 {len(missing)} 个。",
              "## 未收录", "\n".join(f"- {k} — {v}" for k, v in missing.items()) or "无",
              "## 保留旧版", "\n".join(f"- {k}" for k in stale) or "无",
              "## 英文版", "\n".join(f"- [{titles[k]}]({files[k][0]})" for k in order if meta[k]["language"] == "en") or "无",
              "## 未保存的图片", "\n".join(f"- {u}" for u, name in pictures.items() if not name) or "无"]
    pages = set(f for _, f in all_names)
    targets = set(re.findall(r"\]\((docs/[^)#]+\.md)\)", "\n\n".join(contents)))
    if targets != {files[k][0] for k in order}:
        raise ValueError("Catalog and manifest disagree")
    checked = 0
    unresolved = set()
    for file in sorted(pages | {"README.md", "CATALOG.md"}):
        text = (ROOT / file).read_text(encoding="utf-8")
        if len(text.encode()) > 1_000_000:
            print(f"Large article: {file} ({len(text.encode())} bytes)")
        for block in FENCES.split(text)[::2]:
            for m in LINK.finditer(block):
                href = m[3]
                url = urlsplit(href)
                if url.scheme or url.netloc:
                    if normalize(href) and "来源" not in m[2]:
                        unresolved.add(href)
                    continue
                if not url.path:
                    continue
                dest = posixpath.normpath(posixpath.join(posixpath.dirname(file), url.path))
                if not dest.startswith(("docs/", "guide/")) and dest not in {"README.md", "CATALOG.md", "REPORT.md"}:
                    continue
                if dest != "REPORT.md" and not (ROOT / dest).is_file():
                    raise ValueError(f"Missing target {file} => {dest}")
                checked += 1
    report += ["## 目录和链接检查",
               f"已核对 {len(targets)} 个目录入口、{len(pages)} 个正文文件和 {checked} 个相对文件链接。",
               "## 尚未替换为仓库路径的 docs 链接",
               "\n".join("- " + link for link in sorted(unresolved)) or "无"]
    save("REPORT.md", "\n\n".join(report))
    save("state.json", json.dumps({"pages": meta, "missing": missing}, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    build()
