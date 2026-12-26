#!/usr/bin/env python3
"""Pre-commit and pre-push verification for the static site.

Runs the full local check suite in one shot so problems are caught before
anything reaches GitHub. Exits non-zero when a check fails, which blocks the
commit or the push.

Checks
  1. JSON-LD parses on every page
  2. Every internal href/src resolves to a file that exists
  3. Every image reference resolves to a file that exists
  4. ItemList numberOfItems matches the visible card count
  5. FAQPage Question count matches the visible question count
  6. Exactly one H1 per page, exactly one canonical per page
  7. sitemap / feed / llms.txt agree with each other and with the pages
  8. No page is an orphan: everything is reachable from the homepage
  9. Line endings are consistent per file

Usage
  python scripts/check.py            full check, prints a report
  python scripts/check.py --quiet    only print failures (used by the hook)

Exit code 0 means every check passed.
"""

import os
import re
import sys
import json
import glob
import subprocess
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(os.path.join(ROOT, '..'))
BASE_URL = 'https://www.chinapinsfactory.com'
SITEMAP_NS = '{http://www.sitemaps.org/schemas/sitemap/0.9}'

QUIET = '--quiet' in sys.argv

failures = []
notes = []


def fail(check, message):
    failures.append((check, message))


def note(message):
    notes.append(message)


def rel(path):
    return os.path.relpath(os.path.abspath(path), SITE).replace('\\', '/')


def html_files():
    out = []
    for f in sorted(glob.glob(os.path.join(SITE, '**', '*.html'), recursive=True)):
        r = rel(f)
        if r.startswith('.workbuddy') or r.startswith('node_modules') or r.startswith('scripts'):
            continue
        out.append((r, f))
    return out


def load(path):
    return open(path, encoding='utf-8').read()


def resolve(base_rel, href):
    """Resolve an href to a local file.

    Returns the href when it is broken, None when it is external or empty.
    Absolute URLs on our own domain are checked too: a canonical or og:url
    pointing at a page that does not exist is a real fault, not a no-op.
    """
    if href.startswith(('mailto:', 'tel:', '#', 'data:', 'javascript:', '//')):
        return None
    if href.startswith('http://') or href.startswith('https://'):
        if not href.startswith(BASE_URL):
            return None
        path = href[len(BASE_URL):]
        if not path or path.startswith('/') and len(path) == 1:
            path = '/index.html'
        candidate = os.path.join(SITE, path.lstrip('/'))
        if os.path.isdir(candidate):
            candidate = os.path.join(candidate, 'index.html')
        if not os.path.isfile(candidate):
            return href
        return None
    # strip the fragment and query before touching the filesystem
    path = href.split('#')[0].split('?')[0]
    if not path:
        return None
    if path.startswith('/'):
        candidate = os.path.join(SITE, path.lstrip('/'))
    else:
        candidate = os.path.join(os.path.dirname(os.path.join(SITE, base_rel)), path)
    if os.path.isdir(candidate):
        candidate = os.path.join(candidate, 'index.html')
    if not os.path.isfile(candidate):
        return href
    return None


# ---------------------------------------------------------------- 1. JSON-LD
def check_jsonld(pages):
    total = 0
    for r, f in pages:
        text = load(f)
        for i, block in enumerate(re.findall(r'<script type="application/ld\+json">(.*?)</script>', text, re.S)):
            total += 1
            try:
                json.loads(block)
            except Exception as e:
                fail('jsonld', f'{r} block {i + 1}: {str(e)[:90]}')

    # The BlogPosting description must be the same string as the meta
    # description on the same page. A copy-paste between articles leaves
    # the previous article's text behind in the structured data, which
    # no JSON parse will catch.
    for r, f in pages:
        # Only article pages carry a single BlogPosting. The blog index
        # holds a Blog.blogPost array whose entries each describe a
        # different article, and those must not match the index page's
        # own meta description.
        if not (r.startswith('blog/') and not r.endswith('index.html')):
            continue
        text = load(f)
        meta = re.search(r'<meta name="description" content="(.*?)">', text, re.S)
        if not meta:
            continue
        m = re.search(r'"@type":\s*"BlogPosting".*?"description":\s*"(.*?)"', text, re.S)
        if not m:
            continue
        if m.group(1).strip() != meta.group(1).strip():
            fail('jsonld', f'{r}: BlogPosting description differs from the meta description')
    return total


# ------------------------------------------------------- 2/3. links and images
def check_links(pages):
    missing_links = 0
    missing_imgs = 0
    img_total = 0
    for r, f in pages:
        text = load(f)
        for href in re.findall(r'(?:href|src)="([^"]+)"', text):
            bad = resolve(r, href)
            if bad:
                missing_links += 1
                fail('links', f'{r} -> {href}')
        sources = re.findall(r'<img[^>]+src="([^"]+)"', text) + \
                  re.findall(r'<source[^>]+srcset="([^"]+)"', text)
        for src in sources:
            for one in src.split(','):
                p = one.strip().split(' ')[0]
                if not p or p.startswith('http'):
                    continue
                img_total += 1
                bad = resolve(r, p)
                if bad:
                    missing_imgs += 1
                    fail('images', f'{r} -> {p}')
    return missing_links, missing_imgs, img_total


# ------------------------------------------------------- 4/5. structured counts
def check_counts(pages):
    """Verify every ItemList entry is visibly present on its own page.

    Google requires structured data to describe content a visitor can actually
    see. An ItemList entry may point at an anchor, a table row or a card, so
    counting class="card" is not a valid test. Instead each entry's URL or
    name has to appear somewhere in the visible markup.
    """
    itemlist_checked = 0
    faq_checked = 0
    for r, f in pages:
        text = load(f)
        m = re.search(r'"@type":\s*"ItemList".*?"itemListElement":\s*\[(.*?)\]', text, re.S)
        if m:
            block = m.group(1)
            items = re.findall(
                r'\{[^{}]*?"@type":\s*"ListItem".*?\}', block, re.S)
            n_declared = re.search(
                r'"@type":\s*"ItemList".*?"numberOfItems":\s*(\d+)', text, re.S)
            declared = int(n_declared.group(1)) if n_declared else -1
            itemlist_checked += 1

            if declared != len(items):
                fail('itemlist',
                     f'{r}: numberOfItems={declared} but {len(items)} ListItem entries')

            # visible markup = the page minus its own structured data
            visible = re.sub(
                r'<script type="application/ld\+json">.*?</script>', '', text, flags=re.S)

            # The visible title of the card that each entry points at. When an
            # entry's url resolves to a visible card, the name has to match
            # that card's title exactly: Google requires structured data to
            # describe visible content, and a name copied from another entry
            # is a mismatch even though the url is valid.
            card_titles = {}
            for cu, ct in re.findall(
                    r'<h3 class="post-card__title">\s*<a href="([^"]+)"[^>]*>(.*?)</a>',
                    visible, re.S):
                card_titles[cu.split('/')[-1]] = re.sub(r'<[^>]+>', '', ct).strip()

            for item in items:
                url = re.search(r'"url":\s*"([^"]+)"', item)
                name = re.search(r'"name":\s*"([^"]+)"', item)
                if url and name:
                    key = url.group(1).split('/')[-1]
                    card = card_titles.get(key)
                    if card is not None and name.group(1).strip() != card:
                        fail('itemlist',
                             f'{r}: ListItem name does not match the visible card '
                             f'title: {name.group(1)[:50]!r} vs {card[:50]!r}')
                        continue
                probe = None
                if url:
                    probe = url.group(1).split('#')[-1]
                    if probe and probe in visible:
                        continue
                    probe = url.group(1)
                if name and name.group(1).strip() in visible:
                    continue
                label = (name.group(1) if name else url.group(1) if url else '?')
                fail('itemlist',
                     f'{r}: ListItem entry not visible on page: {label[:60]}')
        if '"FAQPage"' in text:
            faq_checked += 1
            n = len(re.findall(r'"@type":\s*"Question"', text))
            vis = len(re.findall(r'class="faq__item"', text))
            if n != vis:
                fail('faq', f'{r}: Question={n} but visible faq items={vis}')
    return itemlist_checked, faq_checked


# ------------------------------------------------------------ 6. h1 + canonical
def check_head(pages):
    for r, f in pages:
        text = load(f)
        h1 = len(re.findall(r'<h1[\s>]', text))
        if h1 != 1:
            fail('h1', f'{r}: found {h1} H1 elements, expected 1')
        can = re.findall(r'<link rel="canonical" href="([^"]+)"', text)
        if len(can) != 1:
            fail('canonical', f'{r}: found {len(can)} canonical tags, expected 1')
        elif not can[0].startswith(BASE_URL):
            fail('canonical', f'{r}: canonical points off-site: {can[0]}')


# ----------------------------------------------------------- 7. machine layer
def check_machine_layer(pages):
    sm_path = os.path.join(SITE, 'sitemap.xml')
    if not os.path.isfile(sm_path):
        fail('sitemap', 'sitemap.xml missing')
        return
    try:
        sm = ET.parse(sm_path).getroot().findall(SITEMAP_NS + 'url')
    except Exception as e:
        fail('sitemap', f'parse error: {e}')
        return
    sm_locs = [u.find(SITEMAP_NS + 'loc').text for u in sm]

    for loc in sm_locs:
        if not loc.startswith(BASE_URL):
            fail('sitemap', f'loc not on site domain: {loc}')

    # every page file should appear in the sitemap
    for r, f in pages:
        if r in ('404.html', 'thank-you.html'):
            continue
        url_variants = {BASE_URL + '/' + r, BASE_URL + '/' + r.replace('index.html', '')}
        if not (url_variants & set(sm_locs)):
            fail('sitemap', f'page not listed: {r}')

    # feed
    feed_path = os.path.join(SITE, 'feed.xml')
    if not os.path.isfile(feed_path):
        fail('feed', 'feed.xml missing')
    else:
        try:
            feed = ET.parse(feed_path).getroot()
            items = feed.findall('.//item')
            for it in items:
                link = it.find('link').text
                if link not in sm_locs:
                    fail('feed', f'link not in sitemap: {link}')
            for it in items:
                title = it.find('title')
                if title is None or not (title.text or '').strip():
                    fail('feed', 'item without title')
            note(f'feed.xml: {len(items)} items')
        except Exception as e:
            fail('feed', f'parse error: {e}')

    # llms.txt
    llms_path = os.path.join(SITE, 'llms.txt')
    if not os.path.isfile(llms_path):
        fail('llms', 'llms.txt missing')
    else:
        text = load(llms_path)
        urls = set(re.findall(r'https://www\.chinapinsfactory\.com/[^\s\)]+', text))
        sm_set = {u.rstrip('/') for u in sm_locs}
        for u in urls:
            if u.rstrip('/') not in sm_set:
                fail('llms', f'URL not in sitemap: {u}')
        note(f'llms.txt: {len(urls)} URLs')

    # robots.txt must point at the sitemap
    rb_path = os.path.join(SITE, 'robots.txt')
    if os.path.isfile(rb_path):
        rb = load(rb_path)
        if 'Sitemap:' not in rb:
            fail('robots', 'no Sitemap: directive')

    note(f'sitemap.xml: {len(sm_locs)} URLs')


# --------------------------------------------------------------- 8. orphans
def check_reachability(pages):
    page_set = {r for r, _ in pages}
    graph = {}
    for r, f in pages:
        text = load(f)
        out = set()
        for href in re.findall(r'(?:href|src)="([^"]+)"', text):
            if href.startswith(('http://', 'https://', 'mailto:', 'tel:', '#', 'data:', '//')):
                continue
            path = href.split('#')[0].split('?')[0]
            if not path:
                continue
            if path.startswith('/'):
                candidate = os.path.join(SITE, path.lstrip('/'))
            else:
                candidate = os.path.join(os.path.dirname(os.path.join(SITE, r)), path)
            if os.path.isdir(candidate):
                candidate = os.path.join(candidate, 'index.html')
            if os.path.isfile(candidate):
                t = rel(candidate)
                if t in page_set and t != r:
                    out.add(t)
        graph[r] = out

    dist = {'index.html': 0}
    queue = ['index.html']
    while queue:
        cur = queue.pop(0)
        for t in graph.get(cur, ()):
            if t not in dist:
                dist[t] = dist[cur] + 1
                queue.append(t)

    # these are reached by the server or by the form handler, not by a link
    expected_orphans = {'404.html', 'thank-you.html'}
    orphans = sorted(p for p in page_set if p not in dist and p not in expected_orphans)
    for o in orphans:
        inbound = sum(1 for s, ts in graph.items() if o in ts)
        fail('reachability', f'orphan page not reachable from homepage: {o} (inbound={inbound})')
    note(f'reachability: {len(dist)}/{len(page_set)} pages reachable from homepage')

    # every directory hub must be reachable and must have entries
    hubs = ['products/index.html', 'guides/index.html', 'company/index.html']
    for h in hubs:
        if h not in page_set:
            fail('hubs', f'hub page missing: {h}')
            continue
        if h not in dist:
            fail('hubs', f'hub page not reachable from homepage: {h}')
        inbound = sum(1 for s, ts in graph.items() if h in ts)
        if inbound < 2:
            fail('hubs', f'hub page has too few entries: {h} (inbound={inbound})')
        note(f'hub {h}: {inbound} inbound links')


# ------------------------------------------------------------ 9. breadcrumbs
DIR_LABELS = {
    'products': 'Products',
    'guides': 'Guides',
    'company': 'Company',
    'blog': 'Blog',
}


def check_crumbs(pages):
    """Every page inside a directory must show a breadcrumb naming the
    directory and linking to its hub page.

    The hub page shows the directory as the current item. The homepage,
    the 404 page and the thank-you page have no breadcrumb.
    """
    checked = 0
    for r, f in pages:
        text = load(f)
        m = re.search(r'<nav class="crumbs".*?</nav>', text, re.S)
        if not m:
            if r not in ('index.html', 'de/index.html', 'es/index.html', '404.html', 'thank-you.html'):
                fail('crumbs', f'{r}: no visible breadcrumb')
            continue
        checked += 1
        body = m.group(0)

        d = os.path.dirname(r).replace('\\', '/')
        if d not in DIR_LABELS:
            continue
        label = DIR_LABELS[d]
        is_hub = os.path.basename(r) == 'index.html'

        if f'>{label}</a>' not in body and f'>{label}</span>' not in body:
            fail('crumbs', f'{r}: breadcrumb is missing the "{label}" level')
            continue

        if is_hub:
            if f'>{label}</a>' in body:
                fail('crumbs', f'{r}: hub breadcrumb links to itself')
        else:
            if f'<a href="/{d}/">{label}</a>' not in body and f'<a href="index.html">{label}</a>' not in body:
                fail('crumbs', f'{r}: breadcrumb does not link to the {d}/ hub page')
            if body.count('aria-current="page"') != 1:
                fail('crumbs', f'{r}: breadcrumb must have exactly one current item')
    note(f'breadcrumbs: {checked} pages carry a visible trail')


# --------------------------------------------------------- 12. article titles
def check_titles(pages):
    """One article, one headline, quoted everywhere.

    The article page owns the headline: it is the <title>, the og:title and
    the twitter:title. The journal index quotes it in three places, and the
    feed quotes it once. Each quote has to match the article page exactly.

    Nothing compared them before, so an index card could show one headline
    while the page it links to showed another, and the blogPost array could
    carry a completely different article's headline without any check
    failing. A visitor clicking through sees the title change.
    """
    titles = {}
    for r, f in pages:
        if not (r.startswith('blog/') and not r.endswith('index.html')):
            continue
        text = load(f)
        m = re.search(r'<title>(.*?)</title>', text, re.S)
        if m:
            titles[os.path.basename(r)[:-5]] = m.group(1).strip()

    if not titles:
        return 0

    checked = 0

    # The article page must agree with its own social cards.
    for r, f in pages:
        if not (r.startswith('blog/') and not r.endswith('index.html')):
            continue
        slug = os.path.basename(r)[:-5]
        if slug not in titles:
            continue
        text = load(f)
        for prop in ('og:title', 'twitter:title'):
            m = re.search(r'<meta property="%s" content="(.*?)">' % prop, text, re.S)
            if not m:
                m = re.search(r'<meta name="%s" content="(.*?)">' % prop, text, re.S)
            if m and m.group(1).strip() != titles[slug]:
                fail('titles', f'{r}: {prop} differs from the article title')
            checked += 1

    def slug_from(url):
        return url.rstrip('/').rsplit('/', 1)[-1].replace('.html', '')

    # The journal index quotes the headline three times.
    index_text = None
    for r, f in pages:
        if r == 'blog/index.html':
            index_text = load(f)
            break

    if index_text:
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>',
                                index_text, re.S):
            try:
                data = json.loads(block)
            except Exception:
                continue
            if data.get('@type') == 'Blog':
                for entry in data.get('blogPost', []):
                    slug = slug_from(entry.get('url', ''))
                    if slug in titles:
                        checked += 1
                        if entry.get('headline', '').strip() != titles[slug]:
                            fail('titles',
                                 f'blog/index.html: blogPost headline for {slug} '
                                 f'differs from the article title')
            if data.get('@type') == 'ItemList':
                for entry in data.get('itemListElement', []):
                    slug = slug_from(entry.get('url', ''))
                    if slug in titles:
                        checked += 1
                        if entry.get('name', '').strip() != titles[slug]:
                            fail('titles',
                                 f'blog/index.html: ItemList name for {slug} '
                                 f'differs from the article title')

        for m in re.finditer(r'post-card__title">\s*<a href="([^"]+)"[^>]*>(.*?)</a>',
                             index_text, re.S):
            slug = slug_from(m.group(1))
            if slug in titles:
                checked += 1
                shown = re.sub(r'<[^>]+>', '', m.group(2)).strip()
                if shown != titles[slug]:
                    fail('titles',
                         f'blog/index.html: card title for {slug} '
                         f'differs from the article title')

    # The feed quotes it once.
    feed_path = os.path.join(SITE, 'feed.xml')
    if os.path.isfile(feed_path):
        feed = io_open_text(feed_path)
        for m in re.finditer(r'<item>\s*<title>(.*?)</title>\s*<link>(.*?)</link>', feed, re.S):
            slug = slug_from(m.group(2))
            if slug in titles:
                checked += 1
                if m.group(1).strip() != titles[slug]:
                    fail('titles',
                         f'feed.xml: title for {slug} differs from the article title')

    return checked


def io_open_text(path):
    with open(path, 'r', encoding='utf-8', newline='') as fh:
        return fh.read()


# --------------------------------------------------------------- 11. navigation
def nav_signature(base_rel, text):
    """The nav as a comparable structure.

    Every page carries the same menu, so the links are resolved to their
    repo-relative targets and compared as a set. Comparing the raw markup
    would fail on the relative prefix alone, because a page in products/
    writes ../guides/index.html where the homepage writes guides/index.html.
    """
    m = re.search(r'<nav class="nav" id="mainNav" aria-label="Primary">(.*?)</nav>',
                  text, re.S)
    if not m:
        return None, None, None
    block = m.group(1)

    def target(href):
        """Repo-relative path a relative or root-relative href points at."""
        path = href.split('#')[0].split('?')[0]
        if not path:
            return ''
        if path.startswith('/'):
            candidate = os.path.normpath(os.path.join(SITE, path.lstrip('/')))
        else:
            candidate = os.path.normpath(os.path.join(
                os.path.dirname(os.path.join(SITE, base_rel)), path))
        if os.path.isdir(candidate):
            candidate = os.path.join(candidate, 'index.html')
        return rel(candidate).replace('\\', '/')

    # top level entries, in document order
    top = [(name, target(href)) for href, name in re.findall(
        r'<li class="nav__item[^"]*">\s*'
        r'<a class="nav__link[^"]*" href="([^"]+)"[^>]*>([^<]*)</a>',
        block, re.S)]
    # second level entries, in document order
    subs = [(name, target(href)) for href, name in re.findall(
        r'<a class="nav__sublink" href="([^"]+)"[^>]*>([^<]*)</a>', block, re.S)]
    return top, subs, block


def check_nav(pages):
    """The header nav is a fixed structure of intent entries.

    The quote entry used to live in the nav as well as in the header button,
    which put the same destination twice next to each other. The nav must not
    grow a second quote entry, and every page must carry the same menu.

    The menu is generated from one definition in scripts/nav_sync.py, so the
    check compares every page against that definition rather than against a
    hard coded list of words. A new page added to the menu therefore cannot
    be forgotten on some other page.
    """
    sys.path.insert(0, ROOT)
    import nav_sync

    expected_top = [(g['label'], g['hub']) for g in nav_sync.NAV_GROUPS]
    expected_top += [(label, path) for path, label in nav_sync.NAV_FLAT]
    expected_subs = [(label, path)
                     for g in nav_sync.NAV_GROUPS for path, label in g['children']]

    for r, f in pages:
        text = load(f)
        top, subs, block = nav_signature(r, text)
        if block is None:
            fail('nav', f'{r}: no navigation list found')
            continue

        if not r.startswith(('de/', 'es/')):
            if top != expected_top:
                fail('nav', f'{r}: nav entries are {top}, expected {expected_top}')
            if subs != expected_subs:
                fail('nav', f'{r}: nav submenu entries are {subs}, expected {expected_subs}')

        # the quote page must not reappear in the nav next to the header button
        if 'request-a-quote' in block:
            fail('nav', f'{r}: nav contains a second quote entry next to the header button')
        # at most one group may be marked as the section the visitor is in
        marked = re.findall(r'<li class="nav__item[^"]*is-active[^"]*">', block)
        if len(marked) > 1:
            fail('nav', f'{r}: {len(marked)} nav items marked as current')
        # at most one link may be the current page
        current = re.findall(r'aria-current="page"', block)
        if len(current) > 1:
            fail('nav', f'{r}: {len(current)} nav links marked as the current page')
        # the header button must still be the quote entry point
        cta = re.search(r'<div class="header__cta">(.*?)</div>', text, re.S)
        if not cta:
            fail('nav', f'{r}: header CTA button missing')
        elif 'request-a-quote' not in cta.group(1):
            fail('nav', f'{r}: header CTA does not point to the quote page')

    note(f'navigation: {len(expected_top)} entries and '
         f'{len(expected_subs)} submenu entries on every page')


# ------------------------------------------------------- 10. undefined classes
def check_classes(pages):
    """Every class used in the markup must exist in the stylesheet.

    A class name with no rule behind it renders nothing. The failure mode is
    silent: a block written as `cta-band` with no `.cta-band` rule simply has
    no background, so light text meant for a dark panel ends up white on
    white. The markup looks correct, so only the rendered result shows it.

    Class names the scripts toggle at runtime count as defined.
    """
    css_path = os.path.join(SITE, 'assets', 'css', 'styles.css')
    css = open(css_path, encoding='utf-8').read()
    known = set(re.findall(r'\.([A-Za-z][A-Za-z0-9_-]*)', css))

    js_dir = os.path.join(SITE, 'assets', 'js')
    for name in sorted(os.listdir(js_dir)):
        if not name.endswith('.js'):
            continue
        js = open(os.path.join(js_dir, name), encoding='utf-8',
                  errors='replace').read()
        known.update(re.findall(r'[\'"]([a-z][a-z0-9_-]{2,})[\'"]', js))

    # Wrapper classes that exist only to group content that descendant
    # selectors already style. They carry no visual effect of their own, so
    # having no rule is not a defect.
    known.update({
        'rows__body',
    })

    checked = 0
    for r, f in pages:
        text = load(f)
        body = text[text.find('<body'):]
        used = set()
        for m in re.finditer(r'class="([^"]+)"', body):
            used.update(m.group(1).split())
        for name in sorted(u for u in used if u not in known):
            fail('classes', f'{r}: class "{name}" has no rule in styles.css')
        checked += 1

    note(f'class names: {checked} pages checked, every class has a rule')


# ------------------------------------------------- 12. accent foreground guard
def check_accent_foreground(pages):
    """Accent backgrounds must not carry a hard-coded light foreground.

    Gold (#C8A45C) behind white text renders at 2.35:1. The button still looks
    like a button, so nothing breaks visibly until someone squints at it. The
    fix belongs in the stylesheet, not in the markup: one semantic token,
    --on-accent, carries the readable foreground for every accent surface and
    each skin decides its own value.

    This guard fails when a rule sets an accent background and then declares a
    foreground that is not --on-accent.
    """
    css_path = os.path.join(SITE, 'assets', 'css', 'styles.css')
    css = open(css_path, encoding='utf-8').read()

    # --on-accent must exist for every skin that defines an accent.
    skins = re.findall(r'--accent-600:\s*([^;]+);', css)
    tokens = re.findall(r'--on-accent:\s*([^;]+);', css)
    if len(tokens) < len(skins):
        fail('accent', f'styles.css defines {len(skins)} accent colours but '
                       f'only {len(tokens)} --on-accent tokens')
    else:
        note(f'accent foreground : {len(skins)} skins, every one has --on-accent')

    # Rules that paint an accent background.
    rules = re.findall(r'([^{}]+)\{([^{}]*)\}', css)
    # A hard-coded light foreground on an accent background is the defect.
    # A token-driven foreground such as var(--ink-800) on var(--accent-500)
    # is a deliberate, readable pairing and must not be flagged.
    light = re.compile(
        r'^#(?:fff|ffffff)\b|^white\b|^rgba?\(\s*255\s*,\s*255\s*,\s*255',
        re.I)
    bad = []
    for selector, body in rules:
        # Only rules that use the accent as a background, not as a text colour.
        if not re.search(r'background(-color)?\s*:[^;]*var\(--accent-', body):
            continue
        fg = re.search(r'(?<!-)\bcolor\s*:\s*([^;]+);', body)
        if not fg:
            continue
        value = fg.group(1).strip()
        if 'var(--on-accent)' in value:
            continue
        if light.match(value):
            bad.append(f'{selector.strip()}: color: {value}')

    for b in bad:
        fail('accent', f'styles.css accent background with hard-coded '
                       f'foreground -> {b}')

    if not bad:
        note(f'accent foreground : {len(skins)} skins, no hard-coded light '
             f'foreground on an accent background')


# ------------------------------------------------------------ 11. line endings
def check_tags(pages):
    """Catch unbalanced container tags.

    A stray closing tag or a missing one does not break the page visually in
    most cases, because browsers repair the markup silently. It shows up as a
    diff that looks like a deletion of indentation, which is exactly the kind
    of change that slips through review. Two articles shipped with a duplicated
    `</ol>` left over from an earlier edit.
    """
    # Void elements never get a closing tag.
    void = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input',
            'link', 'meta', 'param', 'source', 'track', 'wbr'}
    # Elements whose content is raw text, so their body is not markup.
    raw_text = {'script', 'style'}

    for name, path in pages:
        src = open(path, encoding='utf-8', errors='replace').read()
        # Drop comments, script and style bodies.
        src = re.sub(r'<!--.*?-->', '', src, flags=re.S)
        for tag in raw_text:
            src = re.sub(r'<%s\b.*?</%s>' % (tag, tag), '', src,
                         flags=re.S | re.I)

        stack = []
        for m in re.finditer(r'<(/?)([A-Za-z][A-Za-z0-9]*)\b[^>]*?(/?)>', src):
            closing, tag, selfclose = m.group(1), m.group(2).lower(), m.group(3)
            if tag in void or selfclose:
                continue
            if closing:
                if not stack:
                    fail('tags', f'{name}: stray </{tag}> with nothing open')
                    continue
                if stack[-1] != tag:
                    fail('tags', f'{name}: </{tag}> closes <{stack[-1]}>')
                    continue
                stack.pop()
            else:
                stack.append(tag)
        for tag in stack:
            fail('tags', f'{name}: <{tag}> is never closed')


def check_eol(pages):
    """Guard against accidental line ending flips.

    The repo is mixed by design: README.md is LF, SITE-STRUCTURE.md and the
    HTML are CRLF. A flip in either direction produces a huge diff for no
    reason, so each file is compared against the style recorded in git HEAD.
    """
    targets = [rel(f) for _, f in pages]
    targets += ['sitemap.xml', 'feed.xml', 'llms.txt', 'robots.txt',
                'README.md', 'SITE-STRUCTURE.md',
                'assets/css/styles.css', 'assets/js/main.js']

    def style(data):
        crlf = data.count(b'\r\n')
        lf = data.count(b'\n')
        if crlf == lf and crlf > 0:
            return 'CRLF'
        if crlf == 0 and lf > 0:
            return 'LF'
        if crlf == 0 and lf == 0:
            return 'EMPTY'
        return 'MIXED'

    for name in targets:
        path = os.path.join(SITE, name)
        if not os.path.isfile(path):
            continue
        raw = open(path, 'rb').read()
        if b'\r\r\n' in raw:
            fail('eol', f'{name}: doubled carriage returns ({raw.count(b"\\r\\r\\n")} lines)')
            continue
        cur = style(raw)
        if cur == 'MIXED':
            fail('eol', f'{name}: mixed line endings')
            continue
        head = git_blob(name)
        if head is None:
            continue
        old = style(head)
        if old in ('LF', 'CRLF') and cur != old:
            fail('eol', f'{name}: line endings flipped {old} -> {cur}')


def git_blob(name):
    """Return the committed bytes of a file, or None if it is not in HEAD."""
    try:
        out = subprocess.run(
            ['git', 'show', f'HEAD:{name}'],
            cwd=SITE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            timeout=20)
    except Exception:
        return None
    if out.returncode != 0:
        return None
    return out.stdout


def main():
    pages = html_files()
    if not pages:
        print('no HTML pages found', file=sys.stderr)
        return 1

    ld_total = check_jsonld(pages)
    missing_links, missing_imgs, img_total = check_links(pages)
    itemlist_checked, faq_checked = check_counts(pages)
    check_head(pages)
    check_machine_layer(pages)
    check_reachability(pages)
    check_crumbs(pages)
    check_nav(pages)
    check_classes(pages)
    check_tags(pages)
    check_eol(pages)
    check_accent_foreground(pages)
    titles_checked = check_titles(pages)

    if not QUIET:
        print('=' * 62)
        print('LOCAL CHECK')
        print('=' * 62)
        print(f'pages                : {len(pages)}')
        print(f'JSON-LD blocks       : {ld_total}')
        print(f'internal links       : {missing_links} missing')
        print(f'image references     : {img_total} checked, {missing_imgs} missing')
        print(f'ItemList checked     : {itemlist_checked}')
        print(f'FAQPage checked      : {faq_checked}')
        print(f'article titles       : {titles_checked} cross-checked')
        for n in notes:
            print(f'{n}')
        print()

    if failures:
        if not QUIET:
            print('=' * 62)
        print(f'FAILED: {len(failures)} problem(s)', file=sys.stderr)
        for check, message in failures:
            print(f'  [{check}] {message}', file=sys.stderr)
        return 1

    if not QUIET:
        print('=' * 62)
        print('PASS: all local checks passed')
        print('=' * 62)
    else:
        print('local check: PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
