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

import _template

def page(s, all_s):
    return _template.page(s, all_s, b)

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
    (SVC / "index.html").write_text(_template.index_page(svcs, b), encoding="utf-8")
    sm = ROOT / "sitemap.xml"
    lines = [l for l in sm.read_text(encoding="utf-8").splitlines() if "/services/" not in l and "</urlset>" not in l]
    lines.append(f"  <url><loc>{BASE}/services/</loc><lastmod>2026-12-26</lastmod><priority>0.9</priority></url>")
    for s in svcs:
        lines.append(f"  <url><loc>{BASE}/services/{s['slug']}.html</loc><lastmod>2026-12-24</lastmod><priority>0.9</priority></url>")
    lines = [l for l in lines if "/about.html" not in l]
    lines.append(f"  <url><loc>{BASE}/about.html</loc><lastmod>2026-12-26</lastmod><priority>0.7</priority></url>")
    lines.append("</urlset>")
    sm.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"built {len(svcs)} service pages")

if __name__ == "__main__":
    main()
