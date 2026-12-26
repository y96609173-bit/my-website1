"""Builds service landing pages from services.json. Run: python services/_build.py"""
import importlib.util, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("blogbuild", ROOT / "blog" / "_build.py")
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
BASE, WA, esc = b.BASE, b.WA, b.esc
SVC = ROOT / "services"
BENTO = {"esnad": "esnad", "mosadaqah": "mosadaqah", "aldhawaher": "aldhawaher", "elite-finance": "wealth-forum",
         "white-prime": "white-prime", "asasko": "asasko", "rouad-contracting": "alrowad", "park": "park",
         "ziyad-al-ayadi": "ziad-alayadi", "yousef-clinics": "yousef-clinics", "bronze-minaret": "almanara", "ana-kama": "ana-kama"}

def page(s, all_s):
    url = f"{BASE}/services/{s['slug']}.html"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": s["h1"], "serviceType": s["service"], "description": s["description"], "url": url,
         "areaServed": [{"@type": "City", "name": "Jeddah"}, {"@type": "Country", "name": "SA"}],
         "provider": {"@type": "ProfessionalService", "name": "يوسف باعطية", "url": BASE + "/", "telephone": "+966583662379",
                      "address": {"@type": "PostalAddress", "addressLocality": "Jeddah", "addressCountry": "SA"}},
         "offers": [{"@type": "Offer", "name": n, "description": d, "priceCurrency": "SAR",
                     "priceSpecification": {"@type": "PriceSpecification", "minPrice": int(p.replace(",", "")), "priceCurrency": "SAR"}} for n, d, p in s["plans"]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "يوسف باعطية", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "الخدمات", "item": BASE + "/#services"},
            {"@type": "ListItem", "position": 3, "name": s["h1"], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in s["faq"]]}]}
    msg = f"السلام عليكم، أبغى {s['service']}"
    wa = f"{WA}?text={msg}"
    points = "".join(f"<li>{esc(p)}</li>" for p in s["points"])
    plans = "".join(f"<tr><td><strong>{esc(n)}</strong></td><td>{esc(d)}</td><td>{p} ر.س</td></tr>" for n, d, p in s["plans"])
    pricing = (f'<h2>الأسعار</h2><p>كل الأسعار "ابتداءً من"، والسعر النهائي يتحدد حسب احتياجك. التفاصيل الكاملة في <a href="/#pricing">صفحة الباقات</a>.</p><table><thead><tr><th>الباقة</th><th>وش فيها</th><th>ابتداءً من</th></tr></thead><tbody>{plans}</tbody></table>'
               if s["plans"] else '<h2>السعر</h2><p>السعر يتحدد حسب النظام المطلوب، وتستلمه مكتوب قبل ما نبدأ. اكتب لي عن احتياجك على الواتساب.</p>')
    if not s["plans"]:
        ld["@graph"][0].pop("offers", None)
    DEFAULT_STEPS = [["نتكلم عن مشروعك", "على الواتساب: نشاطك، جمهورك، ووش تبي من الموقع أو الهوية."], ["عرض سعر مكتوب", "فيه الصفحات والمدة وجولات التعديل."], ["التصميم:", "أشاركك الشكل وتعطيني ملاحظاتك."], ["التطوير والتسليم:", "موقع سريع ومجرب على الجوال، باسمك."]]
    steps = "".join(f"<li><strong>{esc(a)}</strong> {esc(t)}</li>" for a, t in s.get("steps", DEFAULT_STEPS))
    def shot(h, l):
        img = BENTO.get(h.rsplit("/", 1)[-1].replace(".html", ""))
        if not img:
            return ""
        return f'<img src="/assets/bento/{img}.jpg" alt="{esc(l)}" width="1200" height="543" loading="lazy" decoding="async" style="width:100%;height:auto;aspect-ratio:1200/543;object-fit:cover;margin-bottom:12px">'
    work = "".join(f'<a class="blog-card" href="{h}">{shot(h, l)}<span class="blog-meta">CASE STUDY</span><h2>{esc(l)}</h2><span class="blog-more">شوف دراسة الحالة &larr;</span></a>' for l, h in s["work"])
    sections = "".join(f"<h2>{esc(h)}</h2>" + "".join(f"<p>{esc(t)}</p>" for t in ps) for h, ps in s.get("sections", []))
    faq = "".join(f"<details><summary>{esc(f['q'])}</summary><p>{esc(f['a'])}</p></details>" for f in s["faq"])
    blog = "".join(f'<li><a href="{h}">{esc(l)}</a></li>' for l, h in s["blog"])
    other = "".join(f'<li><a href="/services/{o["slug"]}.html">{esc(o["h1"])}</a></li>' for o in all_s if o["slug"] != s["slug"])
    return f"""{b.head(s['seo_title'], s['description'], url, 'website', ld)}
<body>
{b.HEADER}
    <main class="blog-page">
        <div class="container">
            <article class="article">
                <div class="article-head">
                    <span class="blog-meta">SERVICE / {esc(s['slug'].replace('-', ' ').upper())}</span>
                    <h1>{esc(s['h1'])}</h1>
                    <p class="lead">{esc(s['lead'])}</p>
                    <p class="blog-meta">بقلم <a href="/about.html">يوسف باعطية</a>، مصمم ومطور مواقع وهويات بصرية في جدة &middot; آخر تحديث 26 ديسمبر 2026</p>
                </div>
                <div class="article-body">
                    <aside class="article-cta" style="margin-top:0">
                        <h2>اطلب عرض سعر</h2>
                        <p>اكتب لي على الواتساب عن نشاطك، وأرد عليك بالخطوات والسعر مكتوب قبل ما نبدأ.</p>
                        <a href="{esc(wa)}" target="_blank" rel="noopener">راسلني على الواتساب &larr;</a>
                    </aside>
                    <h2>وش تستلم</h2>
                    <ul>{points}</ul>
                    {sections}
                    {'<h2>أعمال حقيقية من تصميمي</h2>' if work else ''}
                </div>
                {'<section class="blog-list">' + work + '</section>' if work else ''}
                <div class="article-body">
                    {pricing}
                    <h2>كيف نشتغل</h2>
                    <ol>{steps}</ol>
                    <section class="faq"><h2>أسئلة شائعة</h2>{faq}</section>
                    <section class="related"><h2>اقرأ أكثر</h2><ul>{blog}</ul></section>
                    <section class="related"><h2>خدمات ثانية</h2><ul>{other}</ul></section>
                </div>
                <aside class="article-cta">
                    <h2>جاهز نبدأ؟</h2>
                    <p>رسالة وحدة على الواتساب تكفي، وما فيه أي التزام قبل ما تشوف عرض السعر.</p>
                    <a href="{esc(wa)}" target="_blank" rel="noopener">راسلني على الواتساب &larr;</a>
                </aside>
            </article>
        </div>
    </main>
{b.FOOTER}
</body>
</html>
"""

def about_page():
    url = f"{BASE}/about.html"
    title = "من أنا | يوسف باعطية، مصمم مواقع وهويات بصرية في جدة"
    desc = "يوسف باعطية، مصمم ومطور مواقع وهويات بصرية في جدة. أعمل مع شركات ومكاتب في المقاولات والمحاماة والعيادات والتدريب والمنصات المالية، وأسلّم المواقع باسم العميل."
    ld = {"@context": "https://schema.org", "@type": "ProfilePage", "url": url, "name": title, "inLanguage": "ar",
          "mainEntity": dict(b.AUTHOR, **{"@id": BASE + "/#person", "description": desc, "telephone": "+966583662379"})}
    wa = f"{WA}?text=" + "السلام عليكم، أبغى أتكلم عن مشروع"
    sectors = ["مقاولات وهندسة", "محاماة واستشارات", "عيادات ومجمعات طبية", "تدريب وتعليم", "منصات مالية", "مبادرات وشركات تصميم"]
    sl = "".join(f"<li>{esc(x)}</li>" for x in sectors)
    return f"""{b.head(title, desc, url, 'profile', ld)}
<body>
{b.HEADER}
    <main class="blog-page">
        <div class="container">
            <article class="article">
                <div class="article-head">
                    <span class="blog-meta">ABOUT / JEDDAH</span>
                    <h1>يوسف باعطية، مصمم مواقع وهويات بصرية في جدة</h1>
                    <p class="lead">أصمم وأطور مواقع إلكترونية وهويات بصرية لشركات ومكاتب ومبادرات تبي حضور رقمي واضح ورصين وسهل الاستخدام.</p>
                </div>
                <div class="article-body">
                    <h2>وش أسوي</h2>
                    <p>أتولى المشروع من الفكرة حتى الإطلاق: أفهم نشاطك وعميلك أولاً، بعدها أصمم الموقع أو الهوية وأبرمجه بحيث يكون سريع ويشتغل على كل الشاشات. الموقع يُسلَّم باسمك، وعرض السعر يكون مكتوب قبل ما نبدأ.</p>
                    <h2>القطاعات اللي اشتغلت فيها</h2>
                    <ul>{sl}</ul>
                    <p>نفذت 15 موقعاً إلكترونياً، عربية وثنائية اللغة، وكل مشروع له لغته البصرية الخاصة. تقدر تشوف الأعمال ودراسات الحالة في <a href="/#websites">معرض الأعمال</a>.</p>
                    <h2>وين أنا</h2>
                    <p>مقيم في جدة، وأشتغل مع عملاء من مدن المملكة عن بعد عن طريق الواتساب والاجتماعات.</p>
                    <h2>الخدمات</h2>
                    <ul>
                        <li><a href="/services/web-design-jeddah.html">تصميم مواقع في جدة</a></li>
                        <li><a href="/services/brand-identity-jeddah.html">هوية بصرية وشعار</a></li>
                        <li><a href="/services/logo-design-jeddah.html">تصميم شعار</a></li>
                        <li><a href="/services/contracting-company-website.html">موقع شركة مقاولات</a></li>
                        <li><a href="/services/law-firm-website-design.html">موقع مكتب محاماة</a></li>
                        <li><a href="/services/clinic-website-design.html">موقع عيادة</a></li>
                    </ul>
                    <h2>تابعني</h2>
                    <ul>
                        <li><a href="https://www.linkedin.com/in/yousefbatyah/" rel="me noopener">لينكدإن</a></li>
                        <li><a href="https://instagram.com/yousef.baty" rel="me noopener">إنستقرام</a></li>
                        <li><a href="https://www.tiktok.com/@yousefbaty" rel="me noopener">تيك توك</a></li>
                    </ul>
                </div>
                <aside class="article-cta">
                    <h2>عندك مشروع؟</h2>
                    <p>رسالة وحدة على الواتساب تكفي، وما فيه أي التزام قبل ما تشوف عرض السعر.</p>
                    <a href="{esc(wa)}" target="_blank" rel="noopener">راسلني على الواتساب &larr;</a>
                </aside>
            </article>
        </div>
    </main>
{b.FOOTER}
</body>
</html>
"""

def main():
    (ROOT / "about.html").write_text(about_page(), encoding="utf-8")
    svcs = json.loads((SVC / "services.json").read_text(encoding="utf-8"))
    for s in svcs:
        (SVC / f"{s['slug']}.html").write_text(page(s, svcs), encoding="utf-8")
    sm = ROOT / "sitemap.xml"
    lines = [l for l in sm.read_text(encoding="utf-8").splitlines() if "/services/" not in l and "</urlset>" not in l]
    for s in svcs:
        lines.append(f"  <url><loc>{BASE}/services/{s['slug']}.html</loc><lastmod>2026-12-24</lastmod><priority>0.9</priority></url>")
    lines = [l for l in lines if "/about.html" not in l]
    lines.append(f"  <url><loc>{BASE}/about.html</loc><lastmod>2026-12-26</lastmod><priority>0.7</priority></url>")
    lines.append("</urlset>")
    sm.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"built {len(svcs)} service pages")

if __name__ == "__main__":
    main()
