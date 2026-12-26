"""Service page template: same visual language as the home page (bento works, plan cards, hairline grid)."""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
HOME = (ROOT / "index.html").read_text(encoding="utf-8")

def esc(s):
    return html.escape(s, quote=True)

# ---------- data lifted from the home page, so numbers and wording never drift ----------
def _tiles():
    out = {}
    for m in re.finditer(r'<a class="bento-tile (is-\w+)" href="case-study/([\w-]+)\.html" data-category="(\w+)"[^>]*>(.*?)</a>', HOME, re.S):
        cls, slug, cat, body = m.groups()
        kick = re.search(r'bento-kicker">(.*?)\s*<b>', body, re.S)
        title = re.search(r'bento-title">(.*?)</span>', body, re.S)
        tags = re.search(r'bento-tags">(.*?)</span>', body, re.S)
        img = re.search(r'<img src="([^"]+)" alt="([^"]*)" width="(\d+)" height="(\d+)"', body)
        out[slug] = dict(cls=cls, cat=cat, kicker=kick.group(1) if kick else "", title=title.group(1) if title else "",
                         tags=tags.group(1) if tags else "", src="/" + img.group(1), alt=img.group(2), w=img.group(3), h=img.group(4))
    return out

TILES = _tiles()
# identity / logo projects that are not in the websites grid
TILES.setdefault("wejdan", dict(cls="is-wide", cat="legal", kicker="BRAND IDENTITY · LEGAL", title="هوية وجدان الزهراني للمحاماة",
                                 tags="LOGO · BRAND GUIDELINES", src="/assets/wejdan/cover.jpg", alt="هوية وجدان الزهراني للمحاماة", w="1600", h="900"))

def _plans():
    out = {}
    for m in re.finditer(r'<article class="plan[^"]*">(.*?)</article>', HOME, re.S):
        body = m.group(1)
        name = re.search(r"<h3>(.*?)</h3>", body)
        desc = re.search(r'plan-desc">(.*?)</p>', body)
        price = re.search(r"<strong>([\d,]+)</strong>", body)
        saving = re.search(r'plan-saving">(.*?)</p>', body, re.S)
        items = re.findall(r"<li>(.*?)</li>", body)
        if name and price:
            out[name.group(1)] = dict(desc=desc.group(1) if desc else "", price=price.group(1), items=items,
                                      saving=re.sub(r"<[^>]+>", "", saving.group(1)).strip() if saving else "")
    return out

PLANS = _plans()

WORKS = {
    "web-design-jeddah": ["stronger-with-you", "red-bull", "park", "ziyad-al-ayadi", "yousef-clinics", "elite-finance", "rouad-contracting",
                          "bronze-minaret", "ana-kama", "esnad", "mosadaqah", "aldhawaher", "white-prime", "asasko"],
    "contracting-company-website": ["park", "rouad-contracting", "esnad", "white-prime", "asasko"],
    "law-firm-website-design": ["ziyad-al-ayadi", "mosadaqah", "wejdan"],
    "clinic-website-design": ["yousef-clinics", "aldhawaher"],
    "brand-identity-jeddah": ["wejdan", "bronze-minaret", "ana-kama"],
    "logo-design-jeddah": ["wejdan", "bronze-minaret", "ana-kama"],
}
FEATURES = {  # plans that are not on the home page
    "نظام شركة": ["لوحة تحكم للإدارة", "صلاحيات للموظفين", "تقارير وإشعارات", "ربط بالواتساب أو الإيميل عند الطلب", "تسليم باسم الشركة", "صيانة لمدة سنة"],
    "منيو رقمي": ["تصميم مرتب يناسب هويتك", "كود QR جاهز للطباعة", "يفتح على الجوال بدون تطبيق"],
}
PLAN_DESC = {"نظام شركة": "نظام داخلي يستخدمه موظفو شركتك، ويتحدد سعره النهائي حسب النظام.",
             "منيو رقمي": "لمطعم أو كافيه: العميل يمسح الكود ويشوف قائمتك على جواله."}
FACTS = {  # honest, short facts for the hero strip
    "web-design-jeddah": ["تسليم الموقع باسمك", "عربي أو عربي وإنجليزي", "يشتغل على الجوال والكمبيوتر"],
    "contracting-company-website": ["معرض مشاريع مرتب", "زر واتساب لطلب عرض سعر", "عربي وإنجليزي"],
    "law-firm-website-design": ["مجالات العمل بوضوح", "طلب استشارة سهل", "هوية رصينة"],
    "clinic-website-design": ["الأقسام والأطباء", "أوقات العمل والفروع", "زر حجز بالواتساب"],
    "brand-identity-jeddah": ["شعار ونسخه", "ألوان وخطوط محددة", "ملفات للطباعة والشاشات"],
    "logo-design-jeddah": ["نسخ أفقية وعمودية وأيقونة", "بالألوان وأحادية اللون", "ملفات للطباعة والشاشات"],
    "digital-menu-design": ["كود QR جاهز للطباعة", "يفتح على الجوال بدون تطبيق", "للمطاعم والكافيهات"],
    "company-systems-design": ["لوحة تحكم وصلاحيات", "تقارير وإشعارات", "صيانة لمدة سنة"],
}

def _qr(n=25, seed=7):
    import random
    r = random.Random(seed)
    cells = []
    def finder(x0, y0):
        return {(x0 + i, y0 + j) for i in range(7) for j in range(7)
                if i in (0, 6) or j in (0, 6) or (2 <= i <= 4 and 2 <= j <= 4)}
    fx = finder(0, 0) | finder(n - 7, 0) | finder(0, n - 7)
    zone = {(x, y) for x in range(8) for y in range(8)} | {(x, y) for x in range(n - 8, n) for y in range(8)} | {(x, y) for x in range(8) for y in range(n - 8, n)}
    for y in range(n):
        for x in range(n):
            if (x, y) in fx or ((x, y) not in zone and r.random() < 0.48):
                cells.append(f'<rect x="{x}" y="{y}" width="1" height="1"/>')
    return f'<svg viewBox="0 0 {n} {n}" fill="currentColor" aria-hidden="true">{"".join(cells)}</svg>'

MENU_THEMES = [
    dict(k="كافيه مختص", en="SPECIALTY CAFE", name="كوفي لاب", bg="#2b1d15", card="#F3EBDD", ink="#2b1d15", ac="#A8842C",
         cats=["القهوة", "الباردة", "المخبوزات"], items=[("V60 إثيوبي", "22"), ("لاتيه بالبندق", "19"), ("كرواسون لوز", "16"), ("كولد برو", "18")]),
    dict(k="مطعم مشويات", en="GRILL HOUSE", name="مشاوي الديرة", bg="#16291f", card="#F4F0E6", ink="#16291f", ac="#8C2F1E",
         cats=["المشويات", "المقبلات", "الأطباق"], items=[("مشاوي مشكلة", "85"), ("كبدة غنم", "32"), ("أرز بخاري", "24"), ("سلطة فتوش", "18")]),
    dict(k="مخبز وحلويات", en="BAKERY & SWEETS", name="لمسة سكر", bg="#EBD9D0", card="#FBF5EF", ink="#4a2a27", ac="#B5524A",
         cats=["الكيك", "الحلا", "المشروبات"], items=[("تشيز كيك التوت", "26"), ("تيراميسو", "24"), ("كوكيز مارشميلو", "12"), ("موكا باردة", "21")]),
    dict(k="عصيرات ومنعشات", en="JUICE BAR", name="فريش بار", bg="#DDE8D5", card="#F7F9F2", ink="#24401f", ac="#3F7A34",
         cats=["العصائر", "السموذي", "البولز"], items=[("برتقال طازج", "14"), ("سموذي مانجو", "17"), ("أساي بول", "29"), ("موهيتو ليمون", "15")]),
    dict(k="برجر وسناكس", en="BURGER JOINT", name="ستاك", bg="#141414", card="#F2EEE6", ink="#141414", ac="#D2641C",
         cats=["البرجر", "الجوانب", "المشروبات"], items=[("ستاك كلاسيك", "32"), ("دبل تشيز", "41"), ("بطاطس بالجبن", "16"), ("ميلك شيك", "19")]),
    dict(k="مطعم راقٍ", en="FINE DINING", name="مَرسى", bg="#EFECE6", card="#F7F6F2", ink="#111111", ac="#A8842C",
         cats=["المقبلات", "الرئيسية", "الحلا"], items=[("كارباتشو", "48"), ("سي باس مشوي", "96"), ("ريزوتو الفطر", "72"), ("كريم بروليه", "34")]),
]

def menu_phone(t, cls=""):
    chips = "".join(f'<i class="{"on" if i == 0 else ""}">{c}</i>' for i, c in enumerate(t["cats"]))
    rows = "".join(f'<li><span>{n}</span><u></u><b>{p}</b></li>' for n, p in t["items"])
    return (f'<div class="mphone {cls}" style="--mbg:{t["card"]};--mink:{t["ink"]};--mac:{t["ac"]}">'
            f'<div class="mp-top"><strong>{t["name"]}</strong><span>{t["en"]}</span></div>'
            f'<div class="mp-chips">{chips}</div><ul>{rows}</ul>'
            f'<div class="mp-foot"><span>امسح واطلب</span><i></i></div></div>')

def menu_gallery(wa):
    cards = ""
    for i, t in enumerate(MENU_THEMES, 1):
        cards += (f'<a class="mcard" href="{esc(wa)}" target="_blank" rel="noopener" style="--pbg:{t["bg"]}">'
                  f'<span class="mcard-no mono-tag">{i:02d} · {t["en"]}</span>'
                  f'{menu_phone(t)}<span class="mcard-t">{t["k"]}<em>اطلب تصميم مثله &larr;</em></span></a>')
    return ('<section class="svc-section" id="works"><div class="container"><div class="svc-head"><span class="mono-tag">DESIGN EXAMPLES</span>'
            '<h2>أمثلة تصاميم المنيو</h2><p>تصاميم توضيحية توضح كيف ممكن يطلع منيو مطعمك أو كافيهك، كل واحد بشكل وألوان تناسب نشاطه. الأسماء والأسعار للتجربة فقط.</p></div>'
            f'<div class="mgrid">{cards}</div></div></section>')

def visual(slug, keys):
    if keys:
        ks = keys[:3]
        HI = ' fetchpriority="high"'
        figs = "".join(
            f'<figure class="s{i}"><img src="{TILES[k]["src"]}" alt="{esc(TILES[k]["alt"])}" width="{TILES[k]["w"]}" height="{TILES[k]["h"]}"'
            f'{"" if i > 1 else HI} decoding="async"></figure>' for i, k in enumerate(ks, 1))
        return f'<div class="svc-visual svc-shots n{len(ks)}">{figs}<span class="svc-cap mono-tag">FROM MY WORK</span></div>'
    if slug == "digital-menu-design":
        return ('<div class="svc-visual svc-menus">' + menu_phone(MENU_THEMES[2], "m1") + menu_phone(MENU_THEMES[5], "m3") + menu_phone(MENU_THEMES[0], "m2")
                + f'<div class="qrcard">{_qr()}<span>امسح لعرض المنيو</span></div>'
                '<span class="svc-cap mono-tag">ILLUSTRATIVE EXAMPLES</span></div>')
    if slug == "company-systems-design":
        bars = "".join(f'<i style="height:{h}%"></i>' for h in (38, 55, 44, 72, 60, 86, 68))
        rows = "".join(f'<li><span>{a}</span><em>{b}</em><b class="{c}">{d}</b></li>' for a, b, c, d in [
            ("طلب #1042", "العميل أ", "ok", "مكتمل"), ("طلب #1043", "العميل ب", "wip", "قيد التنفيذ"), ("طلب #1044", "العميل ج", "new", "جديد")])
        nav = "".join(f'<i class="{"on" if i == 0 else ""}"></i>' for i in range(5))
        return (f'<div class="svc-visual svc-dash"><div class="win"><div class="bar"><u></u><u></u><u></u></div><div class="body">'
                f'<aside>{nav}</aside><div class="main"><div class="kpis"><div><small>الطلبات</small><strong>128</strong></div>'
                f'<div><small>الموظفون</small><strong>24</strong></div><div class="gold"><small>المبيعات</small><strong>92,400</strong></div></div>'
                f'<div class="chart">{bars}</div><ul>{rows}</ul></div></div></div>'
                f'<span class="svc-cap mono-tag">ILLUSTRATIVE EXAMPLE — SAMPLE DATA</span></div>')
    return ""

def tile(slug, n, uniform):
    t = TILES[slug]
    cls = "is-wide" if uniform else t["cls"]
    kick = f'{t["kicker"]} <b>&middot; {n:02d}</b>'
    tags = f'<span class="bento-tags">{t["tags"]}</span>' if t["tags"] else ""
    return (f'<a class="bento-tile {cls}" href="/case-study/{slug}.html" data-category="{t["cat"]}" style="--d:{n % 4}">'
            f'<span class="bento-top"><span class="bento-kicker">{kick}</span><span class="bento-title">{t["title"]}</span>{tags}</span>'
            f'<span class="bento-go" aria-hidden="true">&larr;</span>'
            f'<span class="bento-shot"><img src="{t["src"]}" alt="{esc(t["alt"])}" width="{t["w"]}" height="{t["h"]}" loading="lazy" decoding="async"></span></a>')

def page(s, all_s, b):
    BASE, WA = b.BASE, b.WA
    slug = s["slug"]
    url = f"{BASE}/services/{slug}.html"
    wa = f"{WA}?text=السلام عليكم، أبغى {s['service']}"
    idx = [x["slug"] for x in all_s].index(slug) + 1

    # structured data
    offers = [{"@type": "Offer", "name": n, "description": d, "priceCurrency": "SAR",
               "priceSpecification": {"@type": "PriceSpecification", "minPrice": int(p.replace(",", "")), "priceCurrency": "SAR"}} for n, d, p in s["plans"]]
    svc = {"@type": "Service", "name": s["h1"], "serviceType": s["service"], "description": s["description"], "url": url,
           "areaServed": {"@type": "Country", "name": "SA"},
           "provider": {"@type": "ProfessionalService", "name": "يوسف باعطية", "url": BASE + "/", "telephone": "+966583662379"}}
    if offers:
        svc["offers"] = offers
    ld = {"@context": "https://schema.org", "@graph": [svc,
          {"@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "يوسف باعطية", "item": BASE + "/"},
              {"@type": "ListItem", "position": 2, "name": "الخدمات", "item": BASE + "/services/"},
              {"@type": "ListItem", "position": 3, "name": s["h1"], "item": url}]},
          {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in s["faq"]]}]}

    head = b.head(s["seo_title"], s["description"], url, "website", ld)
    head = head.replace('<link rel="stylesheet" href="/blog/blog.css">',
                        '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n    <link rel="preload" as="font" type="font/woff2" href="https://fonts.gstatic.com/s/ibmplexsansarabic/v15/Qw3CZRtWPQCuHme67tEYUIx3Kh0PHR9N6Ys43PWrfQ.woff2" crossorigin>\n    <link rel="preload" as="font" type="font/woff2" href="https://fonts.gstatic.com/s/ibmplexsansarabic/v15/Qw3NZRtWPQCuHme67tEYUIx3Kh0PHR9N6YPO_-CRXMR5Kw.woff2" crossorigin>\n    <link rel="preload" as="font" type="font/woff2" href="https://fonts.gstatic.com/s/ibmplexsansarabic/v15/Qw3NZRtWPQCuHme67tEYUIx3Kh0PHR9N6YOG-eCRXMR5Kw.woff2" crossorigin>\n    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cabinet+Grotesk:wght@400;700;800;900&amp;family=IBM+Plex+Sans+Arabic:wght@300;400;500;600;700&amp;family=Space+Grotesk:wght@300;400;500;600;700&amp;display=swap">\n'
                        '    <link rel="stylesheet" href="/works.css">\n    <link rel="stylesheet" href="/service.css">')

    prices = [int(p.replace(",", "")) for _, _, p in s["plans"]]
    price_block = ""
    if prices:
        price_block = f'<div class="svc-price"><small>ابتداءً من</small><strong>{min(prices):,}</strong><em>ر.س</em></div>'
    facts = "".join(f"<li>{esc(f)}</li>" for f in FACTS.get(slug, []))
    points = "".join(f'<li><span>{i:02d}</span><p>{esc(p)}</p></li>' for i, p in enumerate(s["points"], 1))

    blocks = ""
    for i, (h, ps) in enumerate(s.get("sections", []), 1):
        body = "".join(f"<p>{esc(t)}</p>" for t in ps)
        blocks += f'<div class="svc-block"><span class="mono-tag">{i:02d}</span><div><h3>{esc(h)}</h3>{body}</div></div>'

    works = ""
    keys = [k for k in WORKS.get(slug, []) if k in TILES]
    if keys:
        uniform = len(keys) < 6
        tiles = "".join(tile(k, i, uniform) for i, k in enumerate(keys, 1))
        works = (f'<section class="svc-section" id="works"><div class="container"><div class="svc-head"><span class="mono-tag">SELECTED WORKS</span>'
                 f'<h2>أعمال سابقة</h2><p>مشاريع حقيقية نفذتها، تقدر تفتح كل واحد وتشوف التفاصيل.</p></div>'
                 f'<div class="bento{" is-filtered" if uniform else ""}">{tiles}</div></div></section>'
                 '<script defer src="/works.js"></script>')
    if slug == "digital-menu-design":
        works = menu_gallery(wa)

    cards = ""
    for name, desc, price in s["plans"]:
        h = PLANS.get(name)
        items = (h or {}).get("items") or FEATURES.get(name, [])
        lst = "".join(f"<li>{x}</li>" for x in items)
        d = (h or {}).get("desc") or PLAN_DESC.get(name) or desc
        pr = (h or {}).get("price") or price
        sv = f'<p class="plan-saving">{esc(h["saving"])}</p>' if h and h.get("saving") else ""
        msg = f"{WA}?text=السلام عليكم، أبغى {name}"
        cards += (f'<article class="plan"><span class="mono-tag">PACKAGE</span><h3>{esc(name)}</h3><p class="plan-desc">{d}</p>'
                  f'<div class="plan-price"><small>ابتداءً من</small><strong>{pr}</strong><em>ر.س</em></div>{sv}'
                  f'<ul class="plan-list">{lst}</ul><a class="plan-cta" href="{esc(msg)}" target="_blank" rel="noopener">اطلب هذه الباقة <span>&larr;</span></a></article>')
    n = len(s["plans"])
    pricing = ""
    if cards:
        pricing = (f'<section class="svc-section svc-tint" id="pricing"><div class="container"><div class="svc-head"><span class="mono-tag">PRICING / SAR — STARTING FROM</span>'
                   f'<h2>الأسعار</h2><p>كل الأسعار "ابتداءً من"، والسعر النهائي يتحدد حسب احتياجك وتستلمه مكتوباً قبل ما نبدأ.</p></div>'
                   f'<div class="plan-grid plan-grid-{min(n, 3)} svc-plans">{cards}</div></div></section>')

    default_steps = [["نتكلم عن مشروعك", "على الواتساب: نشاطك، جمهورك، ووش تبي من الموقع أو الهوية."], ["عرض سعر مكتوب", "فيه الصفحات والمدة وجولات التعديل."],
                     ["التصميم", "أشاركك الشكل وتعطيني ملاحظاتك."], ["التطوير والتسليم", "موقع سريع ومجرب على الجوال، باسمك."]]
    steps = "".join(f'<li><span>{i:02d}</span><h3>{esc(a.rstrip(":"))}</h3><p>{esc(t.lstrip(":"))}</p></li>' for i, (a, t) in enumerate(s.get("steps", default_steps), 1))
    faq = "".join(f"<details><summary>{esc(f['q'])}</summary><p>{esc(f['a'])}</p></details>" for f in s["faq"])
    other = "".join(f'<a href="/services/{o["slug"]}.html"><span class="mono-tag">{i:02d}</span><strong>{esc(o["service"])}</strong><span class="arr">&larr;</span></a>'
                    for i, o in enumerate([o for o in all_s if o["slug"] != slug], 1))
    blog = "".join(f'<a href="{h}">{esc(l)}</a>' for l, h in s["blog"])

    return f"""{head}
<body class="svc">
{b.HEADER}
    <main>
        <section class="svc-hero">
            <div class="container svc-hero-grid">
                <div class="svc-hero-text">
                    <span class="mono-tag">SERVICE / {idx:02d}</span>
                    <h1>{esc(s['h1'])}</h1>
                    <p class="svc-lead">{esc(s['lead'])}</p>
                    <div class="svc-actions">
                        <a class="svc-btn" href="{esc(wa)}" target="_blank" rel="noopener">اطلب عرض سعر <span>&larr;</span></a>
                        {'<a class="svc-btn ghost" href="#works">' + ('شوف أمثلة التصاميم' if slug == "digital-menu-design" else 'شوف الأعمال') + '</a>' if works else '<a class="svc-btn ghost" href="#pricing">شوف السعر</a>' if pricing else ''}
                    </div>
                </div>
                {visual(slug, keys)}
            </div>
            <span class="svc-ghost" aria-hidden="true">{idx:02d}</span>
        </section>
        <section class="svc-strip">
            <div class="container svc-strip-grid">
                <div class="svc-strip-price">{price_block}</div>
                <ul class="svc-facts">{facts}</ul>
            </div>
        </section>
        <section class="svc-section">
            <div class="container">
                <div class="svc-head"><span class="mono-tag">WHAT YOU GET</span><h2>وش تستلم</h2></div>
                <ul class="svc-points">{points}</ul>
            </div>
        </section>
        <section class="svc-section svc-tint">
            <div class="container svc-blocks">{blocks}</div>
        </section>
        {works}
        {pricing}
        <section class="svc-section">
            <div class="container">
                <div class="svc-head"><span class="mono-tag">PROCESS</span><h2>كيف نشتغل</h2></div>
                <ol class="svc-steps">{steps}</ol>
            </div>
        </section>
        <section class="svc-section svc-tint">
            <div class="container">
                <div class="svc-head"><span class="mono-tag">FAQ</span><h2>أسئلة شائعة</h2></div>
                <div class="faq-list">{faq}</div>
            </div>
        </section>
        <section class="svc-cta">
            <div class="container">
                <span class="mono-tag">LET'S TALK</span>
                <h2>جاهز نبدأ؟</h2>
                <p>رسالة وحدة على الواتساب تكفي، وما فيه أي التزام قبل ما تشوف عرض السعر.</p>
                <a class="svc-btn light" href="{esc(wa)}" target="_blank" rel="noopener">راسلني على الواتساب <span>&larr;</span></a>
            </div>
        </section>
        <section class="svc-section">
            <div class="container">
                <div class="svc-head"><span class="mono-tag">MORE</span><h2>خدمات ثانية</h2></div>
                <div class="svc-other">{other}</div>
                <p class="svc-read">اقرأ أكثر: {blog}</p>
            </div>
        </section>
    </main>
{b.FOOTER}
</body>
</html>
"""


def index_page(all_s, b):
    BASE, WA, esc = b.BASE, b.WA, b.esc
    url = BASE + "/services/"
    title = "خدمات تصميم المواقع والهويات والأنظمة | يوسف باعطية"
    desc = "كل خدمات الاستوديو في مكان واحد: تصميم المواقع، أنظمة الشركات، المنيو الرقمي، الهوية البصرية والشعارات، ومواقع للمقاولات والمحاماة والعيادات. أسعار تبدأ من 300 ر.س."
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "url": url, "name": title, "inLanguage": "ar"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "يوسف باعطية", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "الخدمات", "item": url}]}]}
    head = b.head(title, desc, url, "website", ld)
    pre = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cabinet+Grotesk:wght@400;700;800;900&amp;family=IBM+Plex+Sans+Arabic:wght@300;400;500;600;700&amp;family=Space+Grotesk:wght@300;400;500;600;700&amp;display=swap">\n'
    head = head.replace('<link rel="stylesheet" href="/blog/blog.css">', pre + '    <link rel="stylesheet" href="/service.css">')
    cards = ""
    for i, s in enumerate(all_s, 1):
        prices = [int(p.replace(",", "")) for _, _, p in s["plans"]]
        pr = f'<span class="sx-price">من <b>{min(prices):,}</b> ر.س</span>' if prices else ""
        cards += (f'<a class="sx-card" href="/services/{s["slug"]}.html"><span class="mono-tag">{i:02d}</span>'
                  f'<h2>{esc(s["service"])}</h2><p>{esc(s["lead"])}</p>'
                  f'<span class="sx-foot">{pr}<span class="sx-go">شوف التفاصيل &larr;</span></span></a>')
    wa = f"{WA}?text=" + "السلام عليكم، أبغى أستفسر عن خدماتك"
    return f"""{head}
<body class="svc">
{b.HEADER}
    <main>
        <section class="svc-hero sx-hero">
            <div class="container">
                <span class="mono-tag">SERVICES / INDEX</span>
                <h1>خدماتي</h1>
                <p class="svc-lead">من صفحة تعريفية بسيطة إلى نظام كامل لشركتك. اختر الخدمة وشوف التفاصيل والأسعار والأعمال.</p>
            </div>
        </section>
        <section class="svc-section">
            <div class="container"><div class="sx-grid">{cards}</div></div>
        </section>
        <section class="svc-cta">
            <div class="container">
                <span class="mono-tag">LET'S TALK</span>
                <h2>ما عرفت وش يناسبك؟</h2>
                <p>قل لي عن نشاطك برسالة وحدة، وأقترح عليك الأنسب بدون أي التزام.</p>
                <a class="svc-btn light" href="{esc(wa)}" target="_blank" rel="noopener">راسلني على الواتساب <span>&larr;</span></a>
            </div>
        </section>
    </main>
{b.FOOTER}
</body></html>
"""