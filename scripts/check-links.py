"""Check links in a rendered Hugo site without relying on a running server."""

import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self, file):
        super().__init__()
        self.ids = set()
        self.links = set()
        self.feed(file.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        for key in ("href", "src", "poster"):
            if attrs.get(key):
                self.links.add(attrs[key])
        if attrs.get("property") == "og:image" and attrs.get("content"):
            self.links.add(attrs["content"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    parser.add_argument("--base-url", default="https://rabbithole.wiki/")
    args = parser.parse_args()
    pages = {f.relative_to(args.site): Page(f) for f in args.site.rglob("*.html")}
    if Path("index.html") not in pages:
        parser.error("No index.html in the site directory")

    errors = []
    for source, page in pages.items():
        base = urljoin(args.base_url, source.as_posix())
        for link in sorted(page.links):
            url = urlsplit(urljoin(base, link))
            if url.netloc != urlsplit(args.base_url).netloc:
                continue
            target = Path(unquote(url.path).lstrip("/"))
            if (args.site / target).is_dir():
                target /= "index.html"
            if not (args.site / target).is_file():
                errors.append(f"{source}: missing file for {link}")
            elif target in pages and url.fragment and unquote(url.fragment) not in pages[target].ids:
                errors.append(f"{source}: missing anchor for {link}")

    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Internal links and assets checked across {len(pages)} HTML files.")


if __name__ == "__main__":
    main()
