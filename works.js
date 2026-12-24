/* Index of works: sticky preview follows the hovered / focused row, and the sector filter. */
(function () {
    const index = document.querySelector('.works-index');
    if (!index) return;
    const rows = Array.from(index.querySelectorAll('.work-row'));
    const imgs = Array.from(index.querySelectorAll('.works-preview-img'));
    const num = index.querySelector('.works-preview-num');
    const addr = index.querySelector('.works-preview-addr');
    const desc = index.querySelector('.works-preview-desc');
    const tags = index.querySelector('.works-preview-tags');
    let current = -1;
    let front = 0;

    // warm the cache so swaps are instant
    const warm = () => rows.forEach(r => { const i = new Image(); i.src = r.querySelector('.work-link').dataset.img; });
    if ('requestIdleCallback' in window) requestIdleCallback(warm); else setTimeout(warm, 1500);

    let token = 0;
    function show(row) {
        const i = rows.indexOf(row);
        if (i === current || i < 0) return;
        current = i;
        const my = ++token;
        rows.forEach(r => r.classList.toggle('is-active', r === row));
        const link = row.querySelector('.work-link');
        num.textContent = row.querySelector('.work-num').textContent;
        addr.textContent = link.dataset.addr || '';
        desc.textContent = link.dataset.desc || '';
        tags.textContent = link.dataset.tags || '';

        // load into a detached image first, then swap: the plate never shows a stale picture
        const pre = new Image();
        pre.src = link.dataset.img;
        const swap = () => {
            if (my !== token) return; // a newer row was chosen meanwhile
            const back = 1 - front;
            const el = imgs[back];
            el.src = pre.src;
            el.alt = link.dataset.alt || '';
            const reveal = () => {
                if (my !== token) return;
                if (pre.naturalWidth) el.parentElement.style.aspectRatio = pre.naturalWidth + ' / ' + pre.naturalHeight;
                el.classList.add('is-active');
                imgs[front].classList.remove('is-active');
                front = back;
            };
            (el.decode ? el.decode() : Promise.resolve()).then(reveal, reveal);
        };
        (pre.decode ? pre.decode() : Promise.resolve()).then(swap, swap);
    }

    // while scrolling (desktop), the plate follows the row in the reading zone of the screen
    const wide = window.matchMedia('(min-width: 961px)');
    let ticking = false;
    function followScroll() {
        ticking = false;
        if (!wide.matches) return;
        const box = index.getBoundingClientRect();
        if (box.bottom < 0 || box.top > innerHeight) return;
        const line = innerHeight * 0.42;
        let best = null, dist = Infinity;
        rows.forEach(r => {
            if (r.classList.contains('is-filtered-out')) return;
            const b = r.getBoundingClientRect();
            const d = Math.abs((b.top + b.bottom) / 2 - line);
            if (d < dist) { dist = d; best = r; }
        });
        if (best) show(best);
    }
    window.addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(followScroll); } }, { passive: true });

    rows.forEach(row => {
        const link = row.querySelector('.work-link');
        link.addEventListener('mouseenter', () => show(row));
        link.addEventListener('focus', () => show(row));
    });

    // filter (shares the existing buttons)
    document.querySelectorAll('.project-filter button').forEach(btn => {
        btn.addEventListener('click', () => {
            const f = btn.dataset.filter;
            rows.forEach(r => r.classList.toggle('is-filtered-out', f !== 'all' && r.dataset.category !== f));
            const firstVisible = rows.find(r => !r.classList.contains('is-filtered-out'));
            if (firstVisible) { current = -1; show(firstVisible); }
        });
    });

    show(rows[0]);
})();
