/* Bento works grid: tile colour from each screenshot, reveal on scroll, sector filter. */
(function () {
    const grid = document.querySelector('.bento');
    if (!grid) return;
    const tiles = Array.from(grid.querySelectorAll('.bento-tile'));
    const projects = tiles.filter(t => t.tagName === 'A');

    // colour each tile from its own screenshot: deep tone for dark shots, soft pastel for light ones
    function paint(tile, img) {
        try {
            const c = document.createElement('canvas'); c.width = 32; c.height = 20;
            const x = c.getContext('2d', { willReadFrequently: true });
            x.drawImage(img, 0, 0, 32, 20);
            const d = x.getImageData(0, 0, 32, 20).data;
            let r = 0, g = 0, b = 0, n = 0;
            for (let i = 0; i < d.length; i += 4) { r += d[i]; g += d[i + 1]; b += d[i + 2]; n++; }
            r /= n; g /= n; b /= n;
            const lum = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255;
            if (lum > 0.62) { // light site: pastel tint over bone
                const m = (v, base) => Math.round(v * 0.22 + base * 0.78);
                tile.style.setProperty('--tile-bg', `rgb(${m(r, 239)}, ${m(g, 236)}, ${m(b, 230)})`);
                tile.classList.remove('is-dark');
            } else { // dark site: deepened tone of its own colour
                const k = Math.min(0.62, 0.42 / Math.max(lum, 0.18));
                tile.style.setProperty('--tile-bg', `rgb(${Math.round(r * k)}, ${Math.round(g * k)}, ${Math.round(b * k)})`);
                tile.classList.add('is-dark');
            }
        } catch (e) { /* keep default concrete tile */ }
    }
    projects.forEach(t => {
        const img = t.querySelector('img');
        if (img.complete && img.naturalWidth) paint(t, img);
        else img.addEventListener('load', () => paint(t, img), { once: true });
    });

    // reveal
    if ('IntersectionObserver' in window && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
        const io = new IntersectionObserver(entries => {
            entries.forEach(en => { if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); } });
        }, { rootMargin: '0px 0px -6% 0px', threshold: 0.1 });
        tiles.forEach(t => io.observe(t));
    } else tiles.forEach(t => t.classList.add('is-in'));

    // filter
    document.querySelectorAll('.project-filter button').forEach(btn => {
        btn.addEventListener('click', () => {
            const f = btn.dataset.filter;
            grid.classList.toggle('is-filtered', f !== 'all');
            projects.forEach(t => {
                const out = f !== 'all' && t.dataset.category !== f;
                t.classList.toggle('is-filtered-out', out);
                if (!out) t.classList.add('is-in');
            });
        });
    });
})();
