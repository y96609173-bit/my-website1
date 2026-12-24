/* Lightweight first-party stats: page views and link clicks, sent to STUDIO OS.
   No cookies, no personal data: a random visitor id in localStorage, the page, the link name and where the visit came from. */
(function () {
    if (navigator.webdriver) return;
    var host = location.hostname;
    if (host !== 'www.yousefbatyah.com' && host !== 'yousefbatyah.com') return; // only count the live site
    var ENDPOINT = '/admin/api/track';

    function vid() {
        try {
            var v = localStorage.getItem('yb_vid');
            if (!v) { v = Math.random().toString(36).slice(2, 12) + Date.now().toString(36); localStorage.setItem('yb_vid', v); }
            return v;
        } catch (e) { return 'anon'; }
    }

    function source() {
        try {
            var q = new URLSearchParams(location.search).get('s');
            if (q) { sessionStorage.setItem('yb_src', q); return q; }
            var saved = sessionStorage.getItem('yb_src');
            if (saved) return saved;
            var r = document.referrer ? new URL(document.referrer).hostname : '';
            var s = !r ? 'direct'
                : /tiktok/.test(r) ? 'tiktok'
                : /instagram/.test(r) ? 'instagram'
                : /google\./.test(r) ? 'google'
                : /linkedin|lnkd/.test(r) ? 'linkedin'
                : /whatsapp|wa\.me/.test(r) ? 'whatsapp'
                : /yousefbatyah/.test(r) ? 'site'
                : 'other';
            sessionStorage.setItem('yb_src', s);
            return s;
        } catch (e) { return 'direct'; }
    }

    var page = (function () {
        var p = location.pathname;
        if (p === '/' || p === '/index.html') return 'home';
        if (p.indexOf('/links') === 0) return 'links';
        if (p.indexOf('/case-study/') === 0) return 'case';
        if (p.indexOf('/services/') === 0) return 'service';
        if (p.indexOf('/blog') === 0) return 'blog';
        return 'other';
    })();
    var slug = location.pathname.split('/').pop().replace(/\.html$/, '');
    var src = source();
    var device = matchMedia('(max-width: 820px)').matches ? 'mobile' : 'desktop';

    function send(event, target) {
        var body = JSON.stringify({ e: event, p: page, t: target || '', s: src, v: vid(), d: device });
        try {
            if (navigator.sendBeacon && navigator.sendBeacon(ENDPOINT, new Blob([body], { type: 'text/plain' }))) return;
        } catch (e) { /* fall through */ }
        try { fetch(ENDPOINT, { method: 'POST', body: body, keepalive: true, headers: { 'Content-Type': 'text/plain' } }); } catch (e) { /* ignore */ }
    }

    function nameOf(a) {
        if (a.dataset.track) return a.dataset.track;
        var h = a.getAttribute('href') || '';
        if (/wa\.me|whatsapp/.test(h)) return 'whatsapp';
        if (/tiktok\.com/.test(h)) return 'tiktok';
        if (/instagram\.com/.test(h)) return 'instagram';
        if (/linkedin\.com/.test(h)) return 'linkedin';
        if (h.indexOf('mailto:') === 0) return 'email';
        if (h.indexOf('tel:') === 0) return 'phone';
        if (/#websites|#works/.test(h)) return 'works';
        if (/#pricing/.test(h)) return 'pricing';
        var m = h.match(/\/(case-study|services)\/([\w-]+)/);
        if (m) return (m[1] === 'case-study' ? 'case:' : 'service:') + m[2];
        m = h.match(/\/blog\/([\w-]+)\.html/);
        if (m) return 'article:' + m[1];
        if (/\/blog\/?$/.test(h)) return 'blog';
        return '';
    }

    // page view (case studies and services carry their own slug)
    send('view', page === 'case' || page === 'service' ? slug : '');

    // clicks on links worth counting
    document.addEventListener('click', function (ev) {
        var a = ev.target.closest && ev.target.closest('a[href]');
        if (!a) return;
        var n = nameOf(a);
        if (!n) return;
        if (page === 'home' && a.closest('.bento')) n = 'work:' + n.replace(/^case:/, '');
        send('click', n);
    }, true);

    // the works gallery on the home page: count one view per visit when it scrolls into sight
    var bento = document.querySelector('.bento');
    if (bento && 'IntersectionObserver' in window) {
        var seen = false;
        var io = new IntersectionObserver(function (es) {
            if (!seen && es.some(function (e) { return e.isIntersecting; })) { seen = true; send('view', 'works'); io.disconnect(); }
        }, { threshold: 0.15 });
        io.observe(bento);
    }
})();
