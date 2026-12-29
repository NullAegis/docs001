"""Convert the site's rendered article to Markdown when no usable .md exists."""
from html.parser import HTMLParser
import re


class Article(HTMLParser):
    def __init__(self):
        super().__init__()
        self.output = []
        self.pre = False
        self.inline = False
        self.skip = None
        self.lists = []
        self.row = None
        self.header = False
        self.link = []

    def emit(self, text):
        (self.row if self.row is not None else self.output).append(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if self.skip:
            if tag == self.skip[0]:
                self.skip[1] += 1
            return
        if tag in {"script", "style", "nav", "noscript", "button", "svg", "footer", "template"}:
            self.skip = [tag, 1]
            return
        if tag in {"span", "section", "h2", "h3", "h4", "h5", "h6"} and not self.link:
            ident = a.get("id", "")
            if re.fullmatch(r"[-\w]+", ident) and not self.pre and self.row is None:
                if tag != "span" or not self.output or not self.output[-1].endswith("# "):
                    self.emit(f'\n\n<a name="{ident}"></a>\n\n')
        if tag in ("p", "blockquote", "section", "details", "summary", "article"):
            self.emit("\n\n")
        elif re.fullmatch(r"h[1-6]", tag):
            self.emit("\n\n" + "#" * int(tag[1]) + " ")
        elif tag == "pre":
            self.pre = True
            self.emit("\n\n````\n")
        elif self.pre:
            if tag == "br":
                self.emit("\n")
        elif tag == "code":
            self.inline = True
            self.emit("`")
        elif tag == "a":
            buf = self.row if self.row is not None else self.output
            self.link.append((a.get("href"), buf, len(buf)))
        elif tag == "img":
            src = a.get("src") or a.get("data-src")
            if src and not src.startswith("data:"):
                self.emit(f"![{a.get('alt', '')}]({src})")
        elif tag in ("ul", "ol"):
            self.lists.append(tag)
            self.emit("\n")
        elif tag == "li":
            prefix = "1. " if self.lists and self.lists[-1] == "ol" else "- "
            self.emit("\n" + "  " * (len(self.lists)-1) + prefix)
        elif tag == "br":
            self.emit("\n")
        elif tag == "table":
            self.header = True
            self.emit("\n\n")
        elif tag == "tr":
            self.row = []
        elif tag in ("td", "th"):
            self.emit(" | ")

    def handle_endtag(self, tag):
        if self.skip:
            if self.skip[0] == tag:
                self.skip[1] -= 1
                if not self.skip[1]:
                    self.skip = None
            return
        if tag == "pre":
            self.emit("\n````\n\n")
            self.pre = False
        elif self.pre:
            return
        elif tag == "code" and self.inline:
            self.emit("`")
            self.inline = False
        elif tag == "a" and self.link:
            href, buf, start = self.link.pop()
            if href:
                label = re.sub(r"\s+", " ", "".join(buf[start:])).strip()
                del buf[start:]
                images = re.findall(r"!\[[^\]]*\]\([^)]+\)", label)
                label = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", label).strip()
                if images:
                    buf.append(" ".join(images) + " ")
                if label:
                    label = label.replace("[", "【").replace("]", "】")
                    buf.append(f"[{label}]({href}) ")
        elif tag in ("ul", "ol") and self.lists:
            self.lists.pop()
            self.emit("\n")
        elif tag == "tr" and self.row is not None:
            cells = "".join(self.row).replace("\n", " ").strip()
            self.row = None
            if cells:
                self.emit(cells + " |\n")
                if self.header:
                    self.emit("|" + " --- |" * cells.count("|") + "\n")
                    self.header = False
        elif tag in ("p", "section", "summary", "details", "table") or re.fullmatch(r"h[1-6]", tag):
            self.emit("\n\n")

    def handle_data(self, data):
        if not self.skip:
            if self.pre:
                self.emit(data)
            elif data.strip() or not self.output or not self.output[-1].endswith("\n"):
                self.emit(re.sub(r"\s+", " ", data).replace("|", r"\|") if self.row is not None
                          else re.sub(r"\s+", " ", data))


def render(html):
    for pattern in (r'<article\b[^>]*\bid="mainContent"[^>]*>(.*)</article>',
                    r"<main\b[^>]*>(.*)</main>"):
        region = re.search(pattern, html, re.S | re.I)
        if region:
            parser = Article()
            parser.feed(region[1])
            parser.close()
            body = "".join(parser.output)
            body = re.sub(r"(?m)^([ ]*(?:-|1\.)) +\n\n(?=\S)", r"\1 ", body)
            return re.sub(r"\n(?:[ \t]*\n)+", "\n\n", body).strip()
    raise ValueError("No article or main element")
