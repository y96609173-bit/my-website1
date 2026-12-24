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

    function show(row) {
        const i = rows.indexOf(row);
        if (i === current || i < 0) return;
        current = i;
        rows.forEach(r => r.classList.toggle('is-active', r === row));
        const link = row.querySelector('.work-link');
        const back = 1 - front;
        const screen = imgs[back].parentElement;
        imgs[back].onload = () => {
            if (imgs[back].naturalWidth) screen.style.aspectRatio = imgs[back].naturalWidth + ' / ' + imgs[back].naturalHeight;
        };
        imgs[back].src = link.dataset.img;
        if (imgs[back].complete && imgs[back].naturalWidth) imgs[back].onload();
        imgs[back].alt = link.dataset.alt || '';
        imgs[back].classList.add('is-active');
        imgs[front].classList.remove('is-active');
        front = back;
        num.textContent = row.querySelector('.work-num').textContent;
        addr.textContent = link.dataset.addr || '';
        desc.textContent = link.dataset.desc || '';
        tags.textContent = link.dataset.tags || '';
    }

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
