"""Builds the blog (index + articles) from posts.json. Run: python blog/_build.py
Each post in posts.json: slug, title, seo_title, description, date (YYYY-MM-DD), read_min, lead,
sections [{id, h2, html}], faq [{q, a}], related [[label, href]].
"""
import html, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BLOG = ROOT / "blog"
BASE = "https://www.yousefbatyah.com"
WA = "https://wa.me/966583662379"
AR_MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]

def ar_date(d):
    y, m, dd = d.split("-")
    return f"{int(dd)} {AR_MONTHS[int(m) - 1]} {y}"

def esc(s):
    return html.escape(s, quote=True)

HEADER = """    <header>
        <div class="container navbar">
            <a href="/" class="brand-title">
                <span>يوسف باعطية</span>
                <span class="brand-number">JOURNAL / 01</span>
            </a>
            <button class="nav-toggle" aria-label="القائمة" id="navToggle"><span></span><span></span></button>
            <ul class="nav-links" id="navLinks">
                <li class="nav-dd"><a href="/#pricing" aria-haspopup="true">الخدمات</a><ul class="nav-dd-menu"><li><a href="/services/web-design-jeddah.html">تصميم مواقع</a></li><li><a href="/services/company-systems-design.html">أنظمة الشركات</a></li><li><a href="/services/digital-menu-design.html">منيو رقمي QR</a></li><li><a href="/services/brand-identity-jeddah.html">هوية بصرية</a></li><li><a href="/services/logo-design-jeddah.html">تصميم شعار</a></li><li><a href="/services/contracting-company-website.html">موقع شركة مقاولات</a></li><li><a href="/services/law-firm-website-design.html">موقع مكتب محاماة</a></li><li><a href="/services/clinic-website-design.html">موقع عيادة</a></li></ul></li>
                <li><a href="/#websites">المواقع المختارة</a></li>
                <li><a href="/#marks">الشعارات والهويات</a></li>
                <li><a href="/#pricing">الباقات والأسعار</a></li>
                <li><a href="/blog/">المدونة</a></li>
                <li><a href="/#contact">التواصل</a></li>
            </ul>
        </div>
    </header>"""

import re as _re
_WA_FLOAT = _re.search(r'<a href="https://wa\.me/[^"]*" class="whatsapp-float".*?</a>', (ROOT / "case-study" / "esnad.html").read_text(encoding="utf-8"), _re.S).group(0)
FOOTER = "    " + _WA_FLOAT + '\n    <script src="/index.js"></script>'
_UNUSED = f"""    <a href="{WA}" class="whatsapp-float" target="_blank" rel="noopener" aria-label="تواصل عبر واتساب"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.65.07-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.49-1.77-1.66-2.07-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.880 1.21 3.08c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.69.63.71.23 1.36.2 1.87.12.57-.08 1.76-.72 2.01-1.41.25-.7.25-1.290.17-1.41-.07-.13-.27-.2-.57-.35M12.04 21.5h-.01a9.46 9.46 0 0 1-4.82-1.32l-.35-.21-3.58.94.96-3.49-.23-.36a9.43 9.43 0 0 1-1.45-5.03c0-5.22 4.25-9.47 9.48-9.47 2.53 0 4.91.99 6.7 2.78a9.41 9.41 0 0 1 2.77 6.7c0 5.23-4.25 9.470-9.47 9.47m8.06-17.53A11.32 11.32 0 0 0 12.04.63C5.76.63.65 5.74.65 12.02c0 2.01.52 3.97 1.52 5.7L.55 23.63l6.04-1.58a11.37 11.37 0 0 0 5.44 1.39h.01c6.28 0 11.39-5.11 11.39-11.39 0-3.04-1.18-5.9-3.33-8.06"/></svg></a>
    <script src="/index.js"></script>"""

def head(title, desc, url, og_type, ld):
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{esc(title)}</title>
    <meta name="description" content="{esc(desc)}">
    <meta name="theme-color" content="#F7F6F2">
    <link rel="icon" type="image/png" sizes="32x32" href="/assets/brand/favicon-32.png">
    <link rel="icon" type="image/png" sizes="192x192" href="/assets/brand/icon-192.png">
    <link rel="apple-touch-icon" href="/assets/brand/apple-touch-icon.png">
    <link rel="canonical" href="{url}">
    <link rel="alternate" type="application/rss+xml" title="مدونة يوسف باعطية" href="/blog/feed.xml">
    <meta property="og:url" content="{url}">
    <meta property="og:type" content="{og_type}">
    <meta property="og:site_name" content="يوسف باعطية">
    <meta property="og:locale" content="ar_SA">
    <meta property="og:title" content="{esc(title)}">
    <meta property="og:description" content="{esc(desc)}">
    <meta property="og:image" content="{BASE}/assets/brand/og-image.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{esc(title)}">
    <meta name="twitter:description" content="{esc(desc)}">
    <meta name="twitter:image" content="{BASE}/assets/brand/og-image.jpg">
    <script defer src="/track.js"></script>
    <link rel="stylesheet" href="/index.css">
    <link rel="stylesheet" href="/blog/blog.css">
    <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
    </script>
</head>"""

AUTHOR = {"@type": "Person", "name": "يوسف باعطية", "alternateName": "Yousef Batyah", "url": BASE + "/",
          "jobTitle": "مصمم مواقع وهويات بصرية", "address": {"@type": "PostalAddress", "addressLocality": "Jeddah", "addressCountry": "SA"},
          "sameAs": ["https://instagram.com/yousef.baty", "https://www.tiktok.com/@yousefbaty", "https://www.linkedin.com/in/yousefbatyah/"]}

def build_article(p, all_posts):
    url = f"{BASE}/blog/{p['slug']}.html"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "headline": p["title"], "description": p["description"], "url": url,
         "mainEntityOfPage": url, "image": f"{BASE}/assets/brand/og-image.jpg", "inLanguage": "ar",
         "datePublished": p["date"], "dateModified": p.get("modified", p["date"]), "author": AUTHOR,
         "publisher": {"@type": "Person", "name": "يوسف باعطية", "url": BASE + "/"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "يوسف باعطية", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "المدونة", "item": BASE + "/blog/"},
            {"@type": "ListItem", "position": 3, "name": p["title"], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in p["faq"]]}]}
    toc = "\n".join(f'<li><a href="#{s["id"]}">{esc(s["h2"])}</a></li>' for s in p["sections"])
    body = "\n".join(f'<h2 id="{s["id"]}">{esc(s["h2"])}</h2>\n{s["html"]}' for s in p["sections"])
    faq = "\n".join(f"<details><summary>{esc(f['q'])}</summary><p>{esc(f['a'])}</p></details>" for f in p["faq"])
    related = "\n".join(f'<li><a href="{h}">{esc(l)}</a></li>' for l, h in p["related"])
    others = [o for o in all_posts if o["slug"] != p["slug"]][:3]
    more = "\n".join(f'<li><a href="/blog/{o["slug"]}.html">{esc(o["title"])}</a></li>' for o in others)
    return f"""{head(p['seo_title'], p['description'], url, 'article', ld)}
<body>
{HEADER}
    <main class="blog-page">
        <div class="container">
            <article class="article">
                <nav class="case-back-nav"><a href="/blog/" class="case-back-link">&larr; كل المقالات</a></nav>
                <div class="article-head">
                    <span class="blog-meta">{esc(ar_date(p['date']))} · {p['read_min']} دقائق قراءة · يوسف باعطية</span>
                    <h1>{esc(p['title'])}</h1>
                    <p class="lead">{esc(p['lead'])}</p>
                </div>
                <nav class="toc" aria-label="محتويات المقال"><strong>في هذا المقال</strong><ol>
{toc}
<li><a href="#faq">أسئلة شائعة</a></li></ol></nav>
                <div class="article-body">
{body}
                    <section class="faq" id="faq"><h2>أسئلة شائعة</h2>
{faq}
                    </section>
                    <section class="related"><h2>من أعمالي المرتبطة بالموضوع</h2><ul>
{related}
                    </ul></section>
                </div>
                <aside class="author-box">
                    <span class="blog-meta">ABOUT THE AUTHOR</span>
                    <strong>يوسف باعطية</strong>
                    <p>مصمم ومطور مواقع وهويات بصرية من جدة. صممت مواقع وهويات لشركات مقاولات ومكاتب محاماة ومراكز تدريب ومنصات مالية، وتقدر تشوف الأعمال كاملة في <a href="/#websites">معرض الأعمال</a>.</p>
                </aside>
                <aside class="article-cta">
                    <h2>تبي موقع أو هوية لنشاطك؟</h2>
                    <p>كلمني على الواتساب واشرح لي نشاطك، وأرد عليك بالخطوات والسعر مكتوب قبل ما نبدأ.</p>
                    <a href="{WA}" target="_blank" rel="noopener">راسلني على الواتساب &larr;</a>
                </aside>
                <section class="related"><h2>مقالات ثانية</h2><ul class="article-body">
{more}
                </ul></section>
            </article>
        </div>
    </main>
{FOOTER}
</body>
</html>
"""

def build_index(posts):
    url = f"{BASE}/blog/"
    title = "مدونة يوسف باعطية | تصميم المواقع والهوية البصرية"
    desc = "مقالات عملية عن تصميم المواقع والهويات البصرية لأصحاب المشاريع في السعودية: الأسعار، وش يحتاج موقع شركتك، وكيف تجيب عملاء من الإنترنت."
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": "مدونة يوسف باعطية", "url": url, "description": desc,
          "inLanguage": "ar", "author": AUTHOR,
          "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": f"{BASE}/blog/{p['slug']}.html", "datePublished": p["date"]} for p in posts]}
    cards = "\n".join(f"""<a class="blog-card" href="/blog/{p['slug']}.html">
    <span class="blog-meta">{esc(ar_date(p['date']))} · {p['read_min']} دقائق</span>
    <h2>{esc(p['title'])}</h2>
    <p>{esc(p['description'])}</p>
    <span class="blog-more">اقرأ المقال &larr;</span>
</a>""" for p in posts)
    return f"""{head(title, desc, url, 'website', ld)}
<body>
{HEADER}
    <main class="blog-page">
        <div class="container">
            <div class="blog-head">
                <span class="mono-tag">JOURNAL / BLOG</span>
                <h1>المدونة</h1>
                <p>مقالات قصيرة وعملية لأصحاب المشاريع في السعودية: كيف تختار موقعك وهويتك، وكم تكلف، ووش اللي يخلي العميل يثق فيك ويتواصل معك.</p>
            </div>
            <section class="blog-list">
{cards}
            </section>
        </div>
    </main>
{FOOTER}
</body>
</html>
"""

def main():
    posts = json.loads((BLOG / "posts.json").read_text(encoding="utf-8"))
    posts.sort(key=lambda p: p["date"], reverse=True)
    for p in posts:
        (BLOG / f"{p['slug']}.html").write_text(build_article(p, posts), encoding="utf-8")
    (BLOG / "index.html").write_text(build_index(posts), encoding="utf-8")
    # sitemap: keep non-blog urls, regenerate blog urls
    sm = ROOT / "sitemap.xml"
    lines = [l for l in sm.read_text(encoding="utf-8").splitlines() if "/blog/" not in l and "</urlset>" not in l]
    lines.append(f"  <url><loc>{BASE}/blog/</loc><lastmod>{posts[0]['date']}</lastmod><priority>0.8</priority></url>")
    for p in posts:
        lines.append(f"  <url><loc>{BASE}/blog/{p['slug']}.html</loc><lastmod>{p.get('modified', p['date'])}</lastmod><priority>0.7</priority></url>")
    lines.append("</urlset>")
    sm.write_text("\n".join(lines) + "\n", encoding="utf-8")
    import email.utils, datetime
    def rfc(d):
        return email.utils.format_datetime(datetime.datetime.strptime(d, "%Y-%m-%d").replace(hour=9, tzinfo=datetime.timezone(datetime.timedelta(hours=3))))
    items = "".join(f"<item><title>{esc(p['title'])}</title><link>{BASE}/blog/{p['slug']}.html</link><guid isPermaLink=\"true\">{BASE}/blog/{p['slug']}.html</guid><pubDate>{rfc(p['date'])}</pubDate><description>{esc(p['description'])}</description></item>" for p in posts)
    feed = f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>مدونة يوسف باعطية</title><link>{BASE}/blog/</link><description>مقالات عملية عن تصميم المواقع والهويات البصرية في السعودية</description><language>ar</language>{items}</channel></rss>\n'
    (BLOG / "feed.xml").write_text(feed, encoding="utf-8")
    print(f"built {len(posts)} posts")

if __name__ == "__main__":
    main()
