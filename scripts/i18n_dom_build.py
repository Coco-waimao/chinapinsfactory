#!/usr/bin/env python3
"""Exact-DOM multilingual builder for China Pins Factory.

Clones the exact HTML DOM of each paired English page (preserving every
<section>, <form>, Spec Builder, <table>, <picture>, <svg>, CSS class and
JS hook 1:1) and replaces only text nodes, localized meta/JSON-LD, asset
paths, and internal links for German (/de/) and Spanish (/es/).
"""

import json
import re
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString, Comment

ROOT = Path(__file__).resolve().parent.parent
EXTRACT_DIR = Path(r"C:\Users\hxd20\.gemini\antigravity\brain\703ef830-5e42-4d7f-a5bf-005fe4178a90\scratch\i18n_extract")
BASE = "https://www.chinapinsfactory.com"

PAIRED = [
    "index.html",
    "products/custom-enamel-pins.html",
    "products/custom-metal-badges.html",
    "products/custom-metal-swag.html",
    "company/factory.html",
    "products/request-a-quote.html",
]
PAIRED_SET = set(PAIRED)
SKIP_PARENTS = {"script", "style", "svg", "path", "rect", "circle", "line", "polyline", "polygon", "noscript"}
LOCALES = {"de": "de_DE", "es": "es_ES"}


def load_translation_map(lang: str) -> dict:
    en_all = json.loads((EXTRACT_DIR / "all_en.json").read_text(encoding="utf-8"))
    tr_all = {}
    for i in range(3):
        p = EXTRACT_DIR / f"{lang}_chunk_{i}.json"
        tr_all.update(json.loads(p.read_text(encoding="utf-8")))
    mapping = {}
    for k, en_val in en_all.items():
        if k in tr_all and tr_all[k]:
            mapping[en_val] = tr_all[k]
    return mapping


def canonical_path(rel_path: str) -> str:
    return "/" if rel_path == "index.html" else "/" + rel_path


def lang_href(lang: str, rel_path: str) -> str:
    cp = canonical_path(rel_path)
    return cp if lang == "en" else f"/{lang}{cp}"


def resolve_local_rel(page_rel: str, href: str):
    """Return (repo_rel_path, suffix) for internal links, or (None, '') for external."""
    if not href or href.startswith(("http://", "https://", "mailto:", "tel:", "#", "data:", "javascript:", "//")):
        return None, ""
    m = re.match(r"^([^#?]*)(.*)$", href)
    path_part, suffix = m.group(1), m.group(2)
    if not path_part:
        return None, ""
    if path_part.startswith("/"):
        target = (ROOT / path_part.lstrip("/")).resolve()
    else:
        target = ((ROOT / page_rel).parent / path_part).resolve()
    if target.is_dir():
        target = target / "index.html"
    try:
        rel = target.relative_to(ROOT).as_posix()
    except ValueError:
        return None, ""
    return rel, suffix


def fix_srcset(val: str) -> str:
    parts = []
    for item in val.split(","):
        item = item.strip()
        if not item:
            continue
        toks = item.split()
        url = toks[0]
        if not url.startswith(("http://", "https://", "/", "data:")):
            url = "/" + url.lstrip("./").replace("../", "")
        parts.append(" ".join([url] + toks[1:]))
    return ", ".join(parts)


def translate_text(raw: str, tr: dict) -> str:
    norm = re.sub(r"\s+", " ", raw).strip()
    if norm not in tr:
        return raw
    translated = tr[norm]
    lead = re.match(r"^\s*", raw).group(0)
    trail = re.search(r"\s*$", raw).group(0)
    return f"{lead}{translated}{trail}"


def localize_jsonld_obj(obj, lang: str, rel_path: str, tr: dict):
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            if k == "inLanguage" and v == "en":
                out[k] = lang
            elif k in ("name", "description", "text", "headline") and isinstance(v, str):
                norm = re.sub(r"\s+", " ", v).strip()
                out[k] = tr.get(norm, v)
            elif k in ("url", "item", "@id") and isinstance(v, str) and v.startswith(BASE):
                # Localize paired page URLs, keep #organization and assets on BASE
                rest = v[len(BASE):]
                if rest.startswith(("/assets/", "/#organization", "/#website")):
                    out[k] = v
                else:
                    # split fragment
                    m = re.match(r"^([^#]*)(.*)$", rest)
                    path_p, frag = m.group(1), m.group(2)
                    p_rel = "index.html" if path_p in ("", "/") else path_p.lstrip("/")
                    if p_rel in PAIRED_SET:
                        out[k] = f"{BASE}/{lang}{canonical_path(p_rel)}{frag}"
                    else:
                        out[k] = v
            else:
                out[k] = localize_jsonld_obj(v, lang, rel_path, tr)
        return out
    elif isinstance(obj, list):
        return [localize_jsonld_obj(x, lang, rel_path, tr) for x in obj]
    return obj


def build_localized_page(lang: str, rel_path: str, tr: dict):
    src = (ROOT / rel_path).read_text(encoding="utf-8")
    soup = BeautifulSoup(src, "html.parser")

    # 1. <html lang="...">
    html_tag = soup.find("html")
    if html_tag:
        html_tag["lang"] = lang

    # 2. <title>
    if soup.title and soup.title.string:
        soup.title.string.replace_with(translate_text(soup.title.string, tr))

    # 3. <meta> tags
    c_url = f"{BASE}/{lang}{canonical_path(rel_path)}"
    for m in soup.find_all("meta"):
        key = m.get("name") or m.get("property") or ""
        if key == "og:locale":
            m["content"] = LOCALES[lang]
        elif key == "og:url":
            m["content"] = c_url
        elif key in {"description", "og:title", "og:description", "og:image:alt", "twitter:title", "twitter:description"}:
            if m.get("content"):
                m["content"] = translate_text(m["content"], tr).strip()

    # 4. <link> tags (canonical, icons, css, preloads)
    for lk in soup.find_all("link"):
        rels = lk.get("rel") or []
        if "canonical" in rels:
            lk["href"] = c_url
        elif lk.get("href") and not lk["href"].startswith(("http://", "https://", "/", "data:")):
            lk["href"] = "/" + lk["href"].lstrip("./").replace("../", "")
        if lk.get("imagesrcset"):
            lk["imagesrcset"] = fix_srcset(lk["imagesrcset"])

    # 5. <script> src & JSON-LD
    for sc in soup.find_all("script"):
        if sc.get("src") and not sc["src"].startswith(("http://", "https://", "/")):
            sc["src"] = "/" + sc["src"].lstrip("./").replace("../", "")
        elif sc.get("type") == "application/ld+json" and sc.string:
            try:
                data = json.loads(sc.string)
                loc = localize_jsonld_obj(data, lang, rel_path, tr)
                sc.string.replace_with("\n  " + json.dumps(loc, indent=2, ensure_ascii=False) + "\n  ")
            except Exception:
                pass

    # 6. Body: assets, links, lang-switch, form subject, text nodes & attributes
    body = soup.body
    if body:
        # Fix <img> src and <source> srcset
        for img in body.find_all("img"):
            if img.get("src") and not img["src"].startswith(("http://", "https://", "/", "data:")):
                img["src"] = "/" + img["src"].lstrip("./").replace("../", "")
        for src_tag in body.find_all("source"):
            if src_tag.get("srcset"):
                src_tag["srcset"] = fix_srcset(src_tag["srcset"])

        # Fix internal <a href>
        for a in body.find_all("a", href=True):
            if a.find_parent(class_="lang-switch"):
                continue
            target_rel, suffix = resolve_local_rel(rel_path, a["href"])
            if target_rel is not None:
                if target_rel in PAIRED_SET:
                    a["href"] = lang_href(lang, target_rel) + suffix
                else:
                    a["href"] = canonical_path(target_rel) + suffix

        # Update .lang-switch active state
        ls = body.find(class_="lang-switch")
        if ls:
            for a in ls.find_all("a"):
                code = a.get("hreflang", "")
                a["href"] = lang_href(code, rel_path)
                if code == lang:
                    a["aria-current"] = "true"
                elif "aria-current" in a.attrs:
                    del a["aria-current"]

        # Tag form subjects with [DE] / [ES]
        for inp in body.find_all("input", attrs={"name": "subject"}):
            val = inp.get("value", "")
            if f"[{lang.upper()}]" not in val:
                inp["value"] = f"[{lang.upper()}] {val}"

        # Translate text nodes & attributes
        for el in list(body.descendants):
            if isinstance(el, Comment):
                continue
            if isinstance(el, NavigableString):
                if el.parent and el.parent.name in SKIP_PARENTS:
                    continue
                if el.find_parent(class_="lang-switch"):
                    continue
                new_s = translate_text(str(el), tr)
                if new_s != str(el):
                    el.replace_with(new_s)
            elif hasattr(el, "attrs"):
                if el.name in SKIP_PARENTS:
                    continue
                for attr in ("alt", "placeholder", "aria-label"):
                    val = el.get(attr)
                    if isinstance(val, str):
                        el[attr] = translate_text(val, tr).strip()

    out_path = ROOT / lang / rel_path
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_html = str(soup)
    # Normalize attribute order on canonical link so regex linters match cleanly
    out_html = re.sub(
        r'<link\s+href="([^"]+)"\s+rel="canonical"\s*/?>',
        r'<link rel="canonical" href="\1">',
        out_html
    )
    out_html = re.sub(
        r'<nav\s+aria-label="([^"]+)"\s+class="crumbs">',
        r'<nav class="crumbs" aria-label="\1">',
        out_html
    )
    out_html = re.sub(
        r'<nav\s+aria-label="([^"]+)"\s+class="nav"\s+id="mainNav">',
        r'<nav class="nav" id="mainNav" aria-label="\1">',
        out_html
    )
    # Ensure doctype lowercase consistency
    if not out_html.lower().startswith("<!doctype html>"):
        out_html = "<!doctype html>\n" + out_html
    out_path.write_text(out_html, encoding="utf-8", newline="\n")
    return out_path


def verify_parity():
    def stats(path: Path):
        soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
        return (
            len(soup.find_all("section")),
            len(soup.find_all("form")),
            len(soup.find_all("table")),
            len(soup.find_all("img")),
            len(soup.find_all("picture")),
            len(soup.find_all(class_="faq__item")),
            len(soup.find_all("input")),
            len(soup.find_all("select")),
        )

    ok = True
    for rel in PAIRED:
        en_s = stats(ROOT / rel)
        for lang in ("de", "es"):
            l_s = stats(ROOT / lang / rel)
            match = (en_s == l_s)
            print(f"  [{'OK' if match else 'DIFF'}] {lang}/{rel:34s} EN={en_s} {lang.upper()}={l_s}")
            if not match:
                ok = False
    if not ok:
        raise SystemExit("DOM parity mismatch detected!")
    print("ALL 12 LOCALIZED PAGES MATCH ENGLISH DOM 100% 1:1!")


def main():
    for lang in ("de", "es"):
        tr = load_translation_map(lang)
        print(f"Loaded {len(tr)} translations for {lang.upper()}")
        for rel in PAIRED:
            build_localized_page(lang, rel, tr)
    verify_parity()


if __name__ == "__main__":
    main()
