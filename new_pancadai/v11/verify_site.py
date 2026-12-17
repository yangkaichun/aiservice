#!/usr/bin/env python3
"""pancad 家族交付前靜態驗證：node --check 全 JS + 資源完整性 + i18n key 覆蓋。
用法: python3 verify_site.py [站台目錄, 預設 .]
涵蓋 v6/v7 家族坑：href 的 ?v=N 需 strip 才不會誤報缺檔；
i18n 掃描解析 common + 每頁字典（Object.assign 合併模式），抓 HTML 用了但字典沒定義的 key。"""
import json, os, re, subprocess, glob, sys
import xml.etree.ElementTree as ET
from urllib.parse import unquote, urlsplit, urljoin
from scripts.build_sitemap import HeadMetadata, read_head, public_url as canonical_public_url, EXPECTED_URL_COUNT, XHTML_NS

root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
errors = []

# 1. node --check 全 JS
for f in sorted(glob.glob(os.path.join(root, "js", "*.js"))):
    r = subprocess.run(["node", "--check", f], capture_output=True, text=True)
    if r.returncode != 0:
        errors.append(f"JS {os.path.basename(f)}: {r.stderr.strip()[:200]}")

# 2. 資源完整性（HTML src/href + CSS url；依來源檔案解析相對路徑）
#    同時掃描 /en/、/jp/、新聞專頁、deep-plan 與公開英文案例。
#    education 2.html 是歷史備份，不是公開索引頁，故不納入正式網站驗證。
html_files = [f for f in sorted(glob.glob(os.path.join(root, "*.html"))) if os.path.basename(f) != "education 2.html"]
for lang_dir in ("en", "jp"):
    html_files.extend(glob.glob(os.path.join(root, lang_dir, "*.html")))
for news_dir in ("news", "en/news", "jp/news"):
    html_files.extend(glob.glob(os.path.join(root, news_dir, "*.html")))
html_files.extend(os.path.join(root, rel) for rel in ("deep-plan/index.html", "case-study/pancreasaver_case_study.html"))
html_files = sorted(set(html_files))
head_metadata = {f: read_head(f) for f in html_files}
indexable_html_files = [f for f in html_files if not head_metadata[f].noindex and os.path.relpath(f, root).replace(os.sep, "/") != "en/index.html"]
refs = set()
for f in html_files:
    html = open(f, encoding="utf-8").read()
    for m in re.finditer(r'(?:src|href)="([^"#]+)"', html):
        ref = m.group(1).split("?")[0]
        # Inline JS templates such as href="' + a.url + '" are not files.
        if any(token in ref for token in (" + ", "${", "' +", '" +')):
            continue
        refs.add((f, ref))
for f in glob.glob(os.path.join(root, "css", "*.css")):
    css = open(f, encoding="utf-8").read()
    for m in re.finditer(r'url\(([^)]+)\)', css):
        refs.add((f, m.group(1).strip("'\"").split("?")[0]))
missing = []
for source, ref in sorted(refs):
    if ref.startswith(("http", "mailto:", "tel:", "data:", "javascript:", "#")):
        continue
    path = unquote(urlsplit(ref).path)
    if not path:
        continue
    target = os.path.normpath(os.path.join(root, path.lstrip("/"))) if path.startswith("/") else os.path.normpath(os.path.join(os.path.dirname(source), path))
    if not os.path.exists(target) and not os.path.splitext(target)[1] and os.path.isfile(target + ".html"):
        target += ".html"
    if not os.path.exists(target):
        missing.append(f"{os.path.relpath(source, root)} -> {ref}")

# 2.5 RFC 9727 API Catalog
catalog_errors = []
catalog_path = os.path.join(root, ".well-known", "api-catalog")
if not os.path.isfile(catalog_path):
    catalog_errors.append("missing .well-known/api-catalog")
else:
    try:
        with open(catalog_path, encoding="utf-8") as fh:
            catalog = json.load(fh)
        if not isinstance(catalog.get("linkset"), list) or not catalog["linkset"]:
            catalog_errors.append("linkset must be an array")
        for entry in catalog.get("linkset", []):
            if not entry.get("anchor"):
                catalog_errors.append("catalog entry missing anchor")
            for relation in ("service-desc", "service-doc"):
                if not isinstance(entry.get(relation), list) or not entry[relation] or not entry[relation][0].get("href"):
                    catalog_errors.append(f"catalog entry missing {relation}")
    except (OSError, json.JSONDecodeError) as exc:
        catalog_errors.append(f"invalid api catalog ({exc})")

# 2.6 Agent discovery declarations served by Cloudflare Pages headers.
agent_errors = []
content_signal = "Content-Signal: ai-train=yes, search=yes, ai-input=yes"
robots_path = os.path.join(root, "robots.txt")
if not os.path.isfile(robots_path):
    agent_errors.append("missing robots.txt")
else:
    with open(robots_path, encoding="utf-8") as fh:
        directives = [line.partition("#")[0].strip() for line in fh]
    if content_signal not in directives:
        agent_errors.append("robots.txt must allow search, AI input and training")
    if not any(re.fullmatch(r"user-agent\s*:\s*\*", line, re.I) for line in directives):
        agent_errors.append("missing default robots.txt group")
    if any(re.fullmatch(r"disallow\s*:\s*/\*?", line, re.I) for line in directives):
        agent_errors.append("robots.txt conflicts with the public crawler access policy")
auth_path = os.path.join(root, "auth.md")
headers_path = os.path.join(root, "_headers")
if not os.path.isfile(auth_path) or "# PanCAD.ai auth.md" not in open(auth_path, encoding="utf-8").read():
    agent_errors.append("missing or invalid auth.md")
if not os.path.isfile(headers_path):
    agent_errors.append("missing _headers")
else:
    headers = open(headers_path, encoding="utf-8").read()
    if 'rel="api-catalog"' not in headers or 'rel="service-desc"' not in headers or 'rel="service-doc"' not in headers:
        agent_errors.append("missing API discovery Link relations")
    if content_signal not in headers:
        agent_errors.append("missing Content-Signal declaration")
    for target in ("</sitemap.xml>", "</llms.txt>", "</llms-full.txt>", "</en/llms.txt>", "</jp/llms.txt>"):
        if target not in headers:
            agent_errors.append(f"missing agent discovery link for {target[2:-1]}")

# 3. i18n key 覆蓋（common + 每頁字典合併後，檢查 data-i18n* 使用的 key 都有定義）
key_errs = []
seo_errs = []
zh_only_pages = {
    "landseed-case-study.html",
    "fju-st-lukes-case-study.html",
    "parkone-case-study.html",
    "ntuh-case-study.html",
    "ntuh-cancer-case-study.html",
    "company-notice-20261008.html",
    "deep-plan/index.html",
}
en_only_pages = {"en/partners.html", "en/resources.html", "en/regulatory.html", "case-study/pancreasaver_case_study.html"}
def public_url(f):
    return canonical_public_url(os.path.relpath(f, root).replace(os.sep, "/"))

class SeoHead(HeadMetadata):
    def __init__(self):
        super().__init__()
        self.images = []

    def handle_starttag(self, tag, attrs):
        super().handle_starttag(tag, attrs)
        attrs = dict(attrs)
        if tag == "meta" and (attrs.get("property") in {"og:image", "og:image:url", "og:image:secure_url"} or attrs.get("name") == "twitter:image"):
            self.images.append(attrs.get("content", ""))

def local_target(url):
    parsed = urlsplit(url)
    if parsed.netloc != "www.pancad.ai":
        return None
    path = unquote(parsed.path).lstrip("/")
    if not path or path.endswith("/"):
        path += "index.html"
    target = os.path.join(root, path)
    if not os.path.isfile(target) and os.path.isfile(target + ".html"):
        target += ".html"
    return target

def walk_json(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from walk_json(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk_json(child)

# 3.1 Sitemap must enumerate the current canonical public surface exactly.
sitemap_ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
supplemental_sitemap_urls = {
    "https://www.pancad.ai/case-study/PANCREASaver_High-End_Health_Screening_Case_Study.pdf": "case-study/PANCREASaver_High-End_Health_Screening_Case_Study.pdf",
}
for url, relpath in supplemental_sitemap_urls.items():
    if not os.path.isfile(os.path.join(root, relpath)):
        seo_errs.append(f"sitemap supplemental target missing ({relpath})")

expected_sitemap_urls = {public_url(f) for f in indexable_html_files} | set(supplemental_sitemap_urls)
if len(expected_sitemap_urls) != EXPECTED_URL_COUNT:
    seo_errs.append(f"expected {EXPECTED_URL_COUNT} public sitemap URLs, discovered {len(expected_sitemap_urls)}")
sitemap_path = os.path.join(root, "sitemap.xml")
sitemap_entries = {}
try:
    sitemap_root = ET.parse(sitemap_path).getroot()
    if sitemap_root.tag != sitemap_ns + "urlset":
        seo_errs.append("sitemap.xml must use the sitemap default namespace")
    url_nodes = sitemap_root.findall(sitemap_ns + "url")
    sitemap_urls = [node.findtext(sitemap_ns + "loc") for node in url_nodes]
    if len(sitemap_urls) != EXPECTED_URL_COUNT or any(not url for url in sitemap_urls):
        seo_errs.append(f"sitemap.xml must contain exactly {EXPECTED_URL_COUNT} complete URLs")
    sitemap_entries = {node.findtext(sitemap_ns + "loc"): node for node in url_nodes}
    for url in sitemap_urls:
        if url and (urlsplit(url).path.endswith(".html") or urlsplit(url).query or urlsplit(url).fragment):
            seo_errs.append(f"sitemap.xml contains a redirect/noncanonical URL ({url})")
    if len(sitemap_urls) != len(set(sitemap_urls)):
        seo_errs.append("sitemap.xml contains duplicate URLs")
    missing_sitemap_urls = sorted(expected_sitemap_urls - set(sitemap_urls))
    unexpected_sitemap_urls = sorted(url for url in set(sitemap_urls) - expected_sitemap_urls if url)
    if missing_sitemap_urls:
        seo_errs.append(f"sitemap.xml missing canonical URLs ({', '.join(missing_sitemap_urls[:3])})")
    if unexpected_sitemap_urls:
        seo_errs.append(f"sitemap.xml has unexpected URLs ({', '.join(unexpected_sitemap_urls[:3])})")
    for pdf_url in supplemental_sitemap_urls:
        pdf_entry = sitemap_entries.get(pdf_url)
        if pdf_entry is not None and pdf_entry.findall("{" + XHTML_NS + "}link"):
            seo_errs.append("PDF sitemap entry must not invent HTML language alternates")
except (OSError, ET.ParseError) as exc:
    seo_errs.append(f"invalid sitemap.xml ({exc})")

sitemap_index_path = os.path.join(root, "sitemap_index.xml")
try:
    sitemap_index_root = ET.parse(sitemap_index_path).getroot()
    if sitemap_index_root.tag != sitemap_ns + "sitemapindex":
        seo_errs.append("sitemap_index.xml must use the sitemap default namespace")
    sitemap_index_urls = [node.text for node in sitemap_index_root.findall(sitemap_ns + "sitemap/" + sitemap_ns + "loc") if node.text]
    if sitemap_index_urls != ["https://www.pancad.ai/sitemap.xml"]:
        seo_errs.append("sitemap_index.xml must point only to the canonical sitemap.xml")
except (OSError, ET.ParseError) as exc:
    seo_errs.append(f"invalid sitemap_index.xml ({exc})")

# The English entry remains a noindex redirect, outside the product translation cluster.
english_index = os.path.join(root, "en", "index.html")
if not os.path.isfile(english_index):
    seo_errs.append("missing English entry redirect")
else:
    entry_head = head_metadata[english_index]
    if not entry_head.noindex or entry_head.canonicals != ["https://www.pancad.ai/en/product"] or entry_head.alternates:
        seo_errs.append("en/index.html must be noindex, canonical to /en/product, with no hreflang")
    destinations = []
    for redirect in entry_head.redirects:
        match = re.search(r"url\s*=\s*(.+)$", redirect, re.I)
        if match:
            destinations.append(urljoin("https://www.pancad.ai/en/", match.group(1).strip(" \"'")))
    # Relative product.html is retained for static GitHub mirrors. It is a
    # redirect-only entry, never a canonical or hreflang/sitemap destination.
    valid_entry_targets = {"https://www.pancad.ai/en/product", "https://www.pancad.ai/en/product.html"}
    if len(destinations) != 1 or destinations[0] not in valid_entry_targets:
        seo_errs.append("en/index.html refresh must resolve to the English product page")
    else:
        entry_target = local_target(destinations[0])
        if entry_target is None or not os.path.isfile(entry_target) or read_head(entry_target).canonicals != ["https://www.pancad.ai/en/product"]:
            seo_errs.append("en/index.html redirect target must exist and be canonical to /en/product")

root_entry = read_head(os.path.join(root,"index.html"))
if (not root_entry.noindex or root_entry.canonicals != ["https://www.pancad.ai/en/product"]
        or root_entry.alternates or root_entry.redirects != ["0; url=en/product.html"]):
    seo_errs.append("index.html must be a noindex entry to the English product page")

for f in indexable_html_files:
    html = open(f, encoding="utf-8").read()
    page = os.path.relpath(f, root)
    h1_count = len(re.findall(r'<h1\b', html, re.I))
    if h1_count != 1:
        seo_errs.append(f"{page}: expected 1 h1, found {h1_count}")
    parsed_head = head_metadata[f]
    if parsed_head.canonicals != [public_url(f)]:
        seo_errs.append(f"{page}: canonical mismatch ({parsed_head.canonicals})")
    if parsed_head.redirects:
        seo_errs.append(f"{page}: indexable page must not redirect")
    hreflang = dict(parsed_head.alternates)
    page_path = page.split("/", 1)[1] if page.startswith(("en/", "jp/")) else page
    if page_path == "index.html":
        page_path = ""
    elif page_path.endswith(".html"):
        page_path = page_path[:-5]
    head = SeoHead()
    head.feed(html.split("</head>", 1)[0])
    alternate_links = [link for link in head.links if link.get("hreflang")]
    if len(alternate_links) != len(hreflang):
        seo_errs.append(f"{page}: duplicate hreflang language")
    for link in alternate_links:
        target = local_target(link.get("href", ""))
        if target is None or not os.path.isfile(target):
            seo_errs.append(f"{page}: missing hreflang target ({link.get('href')})")
        else:
            alternate_url = link.get("href", "")
            target_head = head_metadata.get(target) or read_head(target)
            if alternate_url != public_url(target) or target_head.canonicals != [alternate_url]:
                seo_errs.append(f"{page}: hreflang must use self-canonical final URL ({alternate_url})")
            if target_head.noindex or target_head.redirects:
                seo_errs.append(f"{page}: hreflang target must be indexable and not redirect ({alternate_url})")
            if link.get("hreflang") != "x-default" and public_url(f) not in dict(target_head.alternates).values():
                seo_errs.append(f"{page}: missing reciprocal hreflang from {alternate_url}")
    if hreflang and public_url(f) not in hreflang.values():
        seo_errs.append(f"{page}: hreflang lacks a self-reference")
    sitemap_entry = sitemap_entries.get(public_url(f))
    if sitemap_entry is not None:
        xml_alternates = [(node.get("hreflang", ""), node.get("href", ""))
                          for node in sitemap_entry.findall("{" + XHTML_NS + "}link")]
        if len(xml_alternates) != len(dict(xml_alternates)) or dict(xml_alternates) != hreflang:
            seo_errs.append(f"{page}: sitemap XHTML alternates must match HTML head exactly")
        if any(node.get("rel") != "alternate" for node in sitemap_entry.findall("{" + XHTML_NS + "}link")):
            seo_errs.append(f"{page}: invalid sitemap alternate relation")
    for url in head.images:
        target = local_target(url)
        if target is not None and not os.path.isfile(target):
            seo_errs.append(f"{page}: missing social image ({url})")
    if page == "en/index.html" or page in en_only_pages:
        # Event campaign has no translated counterpart. Do not advertise
        # hreflang targets that do not exist.
        if hreflang:
            seo_errs.append(f"{page}: unexpected hreflang for English-only page")
    elif page in zh_only_pages:
        expected_hreflang = {
            "zh-TW": public_url(f),
            "x-default": public_url(f),
        }
        if set(hreflang) != set(expected_hreflang) or any(hreflang.get(k) != v for k, v in expected_hreflang.items()):
            seo_errs.append(f"{page}: hreflang mismatch")
        if len(hreflang) < 2:
            seo_errs.append(f"{page}: incomplete hreflang set")
    else:
        expected_hreflang = {
            "zh-TW": "https://www.pancad.ai/" + page_path,
            "en": "https://www.pancad.ai/en/" + page_path,
            "ja": "https://www.pancad.ai/jp/" + page_path,
            "x-default": "https://www.pancad.ai/" + page_path,
        }
        if page_path.startswith("news/"):
            expected_hreflang["zh-Hant"] = expected_hreflang.pop("zh-TW")
        if page_path in {"duns-registered", "news", "product"}:
            expected_hreflang["x-default"] = expected_hreflang["en"]
        if page in {"zh.html", "jp/index.html"}:
            # English visitors land on the product page, whose translation
            # cluster is separate from the Chinese/Japanese homepage cluster.
            expected_hreflang = {"zh-TW": "https://www.pancad.ai/zh",
                                 "ja": "https://www.pancad.ai/jp/",
                                 "x-default": "https://www.pancad.ai/en/product"}
        if set(hreflang) != set(expected_hreflang) or any(hreflang.get(k) != v for k, v in expected_hreflang.items()):
            seo_errs.append(f"{page}: hreflang mismatch")
        if len(hreflang) < len(expected_hreflang):
            seo_errs.append(f"{page}: incomplete hreflang set")
    for block in re.findall(r'<script\b[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.I | re.S):
        try:
            data = json.loads(block.strip())
            for node in walk_json(data):
                for key in ("logo", "image", "thumbnailUrl", "contentUrl"):
                    values = node.get(key, [])
                    if not isinstance(values, list):
                        values = [values]
                    for url in values:
                        if isinstance(url, str):
                            target = local_target(url)
                            if target is not None and not os.path.isfile(target):
                                seo_errs.append(f"{page}: missing JSON-LD {key} ({url})")
                if node.get("@id") in {"https://www.pancad.ai/#org", "#org"}:
                    seo_errs.append(f"{page}: inconsistent company entity identifier")
                if node.get("@id") == "https://www.pancad.ai/#organization" and "name" in node and node.get("@type") != "Organization":
                    seo_errs.append(f"{page}: company must use Organization")
        except json.JSONDecodeError as exc:
            seo_errs.append(f"{page}: invalid JSON-LD ({exc.msg})")
    used = set(re.findall(r'data-i18n(?:-html|-ph)?="([^"]+)"', html))
    page = os.path.basename(f).replace(".html", "")
    if page == "zh":
        page = "index"
    dicts = [open(os.path.join(root, "js", "i18n-common.js"), encoding="utf-8").read()]
    dpath = os.path.join(root, "js", f"i18n-{page}.js")
    if os.path.exists(dpath):
        dicts.append(open(dpath, encoding="utf-8").read())
    defined = set()
    for d in dicts:
        defined |= set(re.findall(r'^\s{4}([a-zA-Z0-9_]+):\s*["\u201c]', d, re.M))
        defined |= set(re.findall(r',\s*([a-zA-Z0-9_]+):\s*["\u201c]', d))
    mk = used - defined
    if mk:
        key_errs.append(f"{page}: {sorted(mk)}")

print("JS syntax:", "OK" if not errors else errors)
print("Resources:", f"{len(refs)} refs,", "OK" if not missing else missing)
print("API catalog:", "OK" if not catalog_errors else catalog_errors)
print("Agent discovery:", "OK" if not agent_errors else agent_errors)
print("i18n keys:", "OK" if not key_errs else key_errs)
print("SEO/GEO structure:", "OK" if not seo_errs else seo_errs)
if errors or missing or catalog_errors or agent_errors or key_errs or seo_errs:
    sys.exit(1)
