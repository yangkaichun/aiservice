#!/usr/bin/env python3
"""Build sitemap.xml from its curated URL set and current HTML head metadata.

From the site directory:
  python3 scripts/build_sitemap.py --updated-files /tmp/changed-html.txt --date 2026-12-08
  python3 scripts/build_sitemap.py --check

The list contains site-relative file paths, one per line. Blank lines, comments
and non-HTML files are ignored. Existing lastmod/changefreq/priority are retained;
only listed, indexed HTML files receive --date. PDF dates are never rewritten.
The curated 56-entry sitemap is the inventory; adding/removing public pages
requires an intentional inventory and EXPECTED_URL_COUNT update.
"""
import argparse
import copy
import datetime
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
import re
import sys
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ORIGIN = "https://www.pancad.ai"
SITEMAP_NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
XHTML_NS = "http://www.w3.org/1999/xhtml"
EXPECTED_URL_COUNT = 56
ET.register_namespace("", SITEMAP_NS)
ET.register_namespace("xhtml", XHTML_NS)


class HeadMetadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.metas = []

    def handle_starttag(self, tag, attrs):
        values = {k.lower(): v or "" for k, v in attrs}
        if tag.lower() == "link":
            self.links.append(values)
        elif tag.lower() == "meta":
            self.metas.append(values)

    @property
    def canonicals(self):
        return [x.get("href", "") for x in self.links if "canonical" in x.get("rel", "").lower().split()]

    @property
    def alternates(self):
        return [(x.get("hreflang", ""), x.get("href", "")) for x in self.links
                if "alternate" in x.get("rel", "").lower().split() and x.get("hreflang")]

    @property
    def noindex(self):
        return any(x.get("name", "").lower() in {"robots", "googlebot", "bingbot"}
                   and "noindex" in re.split(r"[,\s]+", x.get("content", "").lower()) for x in self.metas)

    @property
    def redirects(self):
        return [x.get("content", "") for x in self.metas if x.get("http-equiv", "").lower() == "refresh"]


def read_head(path):
    parser = HeadMetadata()
    parser.feed(re.split(r"</head\s*>", Path(path).read_text(encoding="utf-8"), maxsplit=1, flags=re.I)[0])
    return parser


def public_url(relative_path):
    """Cloudflare Pages HTML URL policy; English index is a redirect only."""
    rel = PurePosixPath(relative_path).as_posix()
    if rel == "en/index.html":
        return ORIGIN + "/en/product"
    if rel == "index.html":
        return ORIGIN + "/"
    if rel.endswith("/index.html"):
        return ORIGIN + "/" + rel[:-len("index.html")]
    if rel.endswith(".html"):
        rel = rel[:-5]
    return ORIGIN + "/" + rel


def local_path(root, url):
    parsed = urlsplit(url)
    if parsed.scheme != "https" or parsed.netloc != "www.pancad.ai" or parsed.query or parsed.fragment:
        raise ValueError("Expected an absolute canonical-site URL without query/fragment: " + url)
    rel = unquote(parsed.path).lstrip("/")
    if ".." in PurePosixPath(rel).parts or "\\" in rel:
        raise ValueError("Unsafe local URL: " + url)
    if not rel or rel.endswith("/"):
        rel += "index.html"
    target = Path(root) / rel
    if not target.is_file() and not target.suffix and target.with_suffix(".html").is_file():
        target = target.with_suffix(".html")
    if not target.is_file():
        raise ValueError("Missing local URL target: " + url)
    return target


def checked_head(root, path):
    relative = Path(path).relative_to(root).as_posix()
    head = read_head(path)
    expected = public_url(relative)
    if head.noindex or head.redirects or relative == "en/index.html":
        raise ValueError("Sitemap cannot include noindex/redirect page: " + relative)
    if head.canonicals != [expected]:
        raise ValueError(f"{relative}: expected canonical {expected}, got {head.canonicals}")
    if len(head.alternates) != len(dict(head.alternates)):
        raise ValueError(relative + ": duplicate hreflang")
    for language, url in head.alternates:
        target = local_path(root, url)
        expected_target = public_url(target.relative_to(root).as_posix())
        if url != expected_target:
            raise ValueError(f"{relative}: hreflang {language} points to redirect URL {url}")
        target_head = read_head(target)
        if target_head.noindex or target_head.redirects or target_head.canonicals != [url]:
            raise ValueError(f"{relative}: hreflang {language} target is not indexable/self-canonical: {url}")
    return head


def updated_paths(list_path):
    if list_path is None:
        return set()
    result = set()
    for line in list_path.read_text(encoding="utf-8").splitlines():
        rel = line.strip()
        if not rel or rel.startswith("#"):
            continue
        path = PurePosixPath(rel)
        if path.is_absolute() or ".." in path.parts or "\\" in rel:
            raise ValueError("Updated file must be site-relative: " + rel)
        if path.suffix == ".html":
            result.add(path.as_posix())
    return result


def build(root, source, updated=None, update_date=None):
    root = Path(root).resolve()
    updated = updated or set()
    if updated and not update_date:
        raise ValueError("--date is required with changed HTML files")
    if update_date:
        datetime.date.fromisoformat(update_date)
    for rel in updated:
        if not (root / rel).is_file():
            raise ValueError("Changed HTML file does not exist: " + rel)
    original = ET.parse(source).getroot()
    q = "{" + SITEMAP_NS + "}"
    if original.tag != q + "urlset":
        raise ValueError("Source must be a sitemap urlset")
    entries = original.findall(q + "url")
    if len(entries) != EXPECTED_URL_COUNT:
        raise ValueError(f"Expected {EXPECTED_URL_COUNT} curated sitemap entries, got {len(entries)}")
    result = ET.Element(q + "urlset")
    seen = set()
    used_updated = set()
    for entry in entries:
        old_url = entry.findtext(q + "loc")
        if not old_url:
            raise ValueError("Sitemap entry is missing loc")
        path = local_path(root, old_url)
        rel = path.relative_to(root).as_posix()
        is_html = path.suffix == ".html"
        head = checked_head(root, path) if is_html else None
        canonical = head.canonicals[0] if head else old_url
        if not is_html and path.suffix.lower() != ".pdf":
            raise ValueError("Unexpected non-HTML sitemap asset: " + rel)
        if canonical in seen:
            raise ValueError("Duplicate final canonical URL: " + canonical)
        seen.add(canonical)
        node = ET.SubElement(result, q + "url")
        ET.SubElement(node, q + "loc").text = canonical
        if head:
            for language, url in head.alternates:
                ET.SubElement(node, "{" + XHTML_NS + "}link", {"rel": "alternate", "hreflang": language, "href": url})
        lastmod_exists = False
        for child in entry:
            if child.tag in {q + "loc", "{" + XHTML_NS + "}link"}:
                continue
            item = copy.deepcopy(child)
            if item.tag == q + "lastmod":
                lastmod_exists = True
                if is_html and rel in updated:
                    item.text = update_date
                    used_updated.add(rel)
            node.append(item)
        if is_html and rel in updated and not lastmod_exists:
            ET.SubElement(node, q + "lastmod").text = update_date
            used_updated.add(rel)
    ET.indent(result, space="  ")
    payload = ET.tostring(result, encoding="utf-8", xml_declaration=True) + b"\n"
    return payload, {"entries": len(seen), "html_dates_updated": sorted(used_updated),
                     "unindexed_html_not_added": sorted(updated - used_updated)}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--source-sitemap", type=Path, help="Defaults to ROOT/sitemap.xml; can preserve dates from a previous snapshot")
    parser.add_argument("--output", type=Path, help="Defaults to ROOT/sitemap.xml")
    parser.add_argument("--updated-files", type=Path, help="UTF-8 file of site-relative changed HTML paths")
    parser.add_argument("--date", help="Actual modification date, YYYY-MM-DD; only applies to listed HTML pages")
    parser.add_argument("--check", action="store_true", help="Compare generated bytes without writing any sitemap")
    args = parser.parse_args()
    try:
        root = args.root.resolve()
        source = args.source_sitemap or root / "sitemap.xml"
        output = args.output or root / "sitemap.xml"
        payload, report = build(root, source, updated_paths(args.updated_files), args.date)
        if args.check:
            if not output.is_file() or output.read_bytes() != payload:
                raise ValueError("Sitemap is out of date; run this command without --check to regenerate")
            print(f"Sitemap OK: {report['entries']} canonical entries; HTML alternates match head metadata")
        else:
            output.write_bytes(payload)
            print(f"Wrote {output}: {report['entries']} entries; {len(report['html_dates_updated'])} HTML lastmod values updated")
        if report["unindexed_html_not_added"]:
            print("Unindexed HTML not added:", ", ".join(report["unindexed_html_not_added"]))
    except (OSError, ValueError, ET.ParseError) as exc:
        parser.exit(1, "Sitemap error: " + str(exc) + "\n")


if __name__ == "__main__":
    main()
