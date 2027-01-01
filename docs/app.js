(() => {
  'use strict';

  // --- 1. Ambient Floating Particles Canvas ---
  const canvas = document.getElementById('bgParticles');
  if (canvas) {
    const ctx = canvas.getContext('2d');
    let cw = 0, ch = 0;
    const pts = [];
    const COUNT = 44;

    function resize() {
      cw = canvas.width = window.innerWidth;
      ch = canvas.height = window.innerHeight;
    }
    resize();
    window.addEventListener('resize', resize, { passive: true });

    for (let i = 0; i < COUNT; i++) {
      pts.push({
        x: Math.random() * cw,
        y: Math.random() * ch,
        r: 1.2 + Math.random() * 2.4,
        vx: (Math.random() - 0.5) * 0.25,
        vy: -0.18 - Math.random() * 0.35,
        hue: i % 2 === 0 ? '56, 189, 248' : '192, 132, 252',
        a: 0.25 + Math.random() * 0.55,
      });
    }

    let rafId = 0;
    function tick() {
      ctx.clearRect(0, 0, cw, ch);
      for (const p of pts) {
        p.x += p.vx;
        p.y += p.vy;
        if (p.y < -10) { p.y = ch + 10; p.x = Math.random() * cw; }
        if (p.x < -10) p.x = cw + 10;
        if (p.x > cw + 10) p.x = -10;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        ctx.fillStyle = `rgba(${p.hue}, ${p.a})`;
        ctx.fill();
      }
      rafId = requestAnimationFrame(tick);
    }
    document.addEventListener('visibilitychange', () => {
      if (document.hidden) cancelAnimationFrame(rafId);
      else rafId = requestAnimationFrame(tick);
    });
    rafId = requestAnimationFrame(tick);
  }

  // --- 2. Embedded Launch Trailer Controls ---
  const video = document.getElementById('promoVideo');
  const overlay = document.getElementById('videoOverlay');
  const btnWatch = document.getElementById('btnWatchTrailer');

  function startTrailerWithSound() {
    if (!video) return;
    video.muted = false;
    video.volume = 0.85;
    video.currentTime = 0;
    video.play().catch(() => {
      video.muted = true;
      video.play().catch(() => {});
    });
    if (overlay) overlay.classList.add('hidden');
  }

  if (overlay) overlay.addEventListener('click', startTrailerWithSound);
  if (video) {
    video.addEventListener('play', () => { if (overlay) overlay.classList.add('hidden'); });
  }
  if (btnWatch) {
    btnWatch.addEventListener('click', () => {
      document.getElementById('trailer')?.scrollIntoView({ behavior: 'smooth', block: 'center' });
      setTimeout(startTrailerWithSound, 280);
    });
  }

  // --- 3. Interactive App Tour Tabs ---
  const tourImg = document.getElementById('tourImg');
  const tourCaption = document.getElementById('tourCaption');
  document.querySelectorAll('.tour-tab').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.tour-tab').forEach((b) => b.classList.remove('active'));
      btn.classList.add('active');
      if (tourImg) {
        tourImg.style.opacity = '0.35';
        setTimeout(() => {
          tourImg.src = btn.dataset.shot;
          tourImg.style.opacity = '1';
        }, 110);
      }
      if (tourCaption) tourCaption.textContent = btn.dataset.caption || '';
    });
  });

  // --- 4. Live Interactive Site Theme Switcher ---
  document.querySelectorAll('.theme-pill').forEach((pill) => {
    pill.addEventListener('click', () => {
      document.querySelectorAll('.theme-pill').forEach((p) => p.classList.remove('active'));
      pill.classList.add('active');
      document.documentElement.setAttribute('data-theme', pill.dataset.siteTheme || 'anime-night');
    });
  });

  // --- 5. Searchable 4K Catalog Showcase ---
  const ALIASES = {
    jjk: ['jujutsu kaisen', 'gojo', 'sukuna', 'yuji', 'choso'],
    aot: ['attack on titan', 'eren', 'levi', 'titan'],
    snk: ['attack on titan', 'eren', 'levi'],
    solo: ['solo leveling', 'igris', 'iron', 'jinwoo'],
    sl: ['solo leveling', 'igris', 'iron'],
    dbz: ['dragon ball', 'goku'],
    dbs: ['dragon ball', 'goku'],
    op: ['one piece', 'luffy', 'zoro'],
    ds: ['demon slayer', 'giyu', 'tanjiro'],
    kny: ['demon slayer', 'giyu'],
    mha: ['my hero academia', 'all for one'],
    wistoria: ['wistoria: wand and sword'],
    tensura: ['tensura (slime)', 'slime', 'rimuru'],
    slime: ['tensura (slime)'],
    gs: ['goblin slayer'],
    sakamoto: ['sakamoto days'],
    jigokuraku: ["hell's paradise"],
    wb: ['wind breaker'],
    winbre: ['wind breaker'],
    mashle: ['mashle'],
  };

  const NEW_CATS = new Set([
    'Wistoria: Wand and Sword', 'Goblin Slayer', 'Sakamoto Days',
    "Hell's Paradise", 'Wind Breaker', 'Mashle', 'Tensura (Slime)', 'Shield Hero'
  ]);

  let showcaseItems = [];
  let activeCat = 'all';

  const gridEl = document.getElementById('catalogGrid');
  const emptyEl = document.getElementById('catalogEmpty');
  const searchEl = document.getElementById('catalogSearch');
  const seriesEl = document.getElementById('seriesTags');

  // Preview modal
  const modal = document.getElementById('wpModal');
  const modalImg = document.getElementById('modalImg');
  const modalTitle = document.getElementById('modalTitle');
  const modalModel = document.getElementById('modalModel');
  const modalCat = document.getElementById('modalCat');
  const modalRes = document.getElementById('modalRes');

  function openModal(item) {
    if (!modal) return;
    modalImg.src = item.thumb;
    modalImg.alt = item.title;
    modalTitle.textContent = item.title;
    modalModel.textContent = item.model;
    modalCat.textContent = `${item.category} · ${item.sizeMB} MB`;
    modalRes.textContent = item.res;
    modal.hidden = false;
  }
  function closeModal() { if (modal) modal.hidden = true; }
  document.getElementById('modalClose')?.addEventListener('click', closeModal);
  document.getElementById('modalCloseBtn')?.addEventListener('click', closeModal);
  modal?.addEventListener('click', (e) => { if (e.target === modal) closeModal(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeModal(); });

  function matchesQuery(item, q) {
    if (!q) return true;
    const hay = `${item.title} ${item.category} ${item.model}`.toLowerCase();
    if (hay.includes(q)) return true;
    const expanded = ALIASES[q];
    if (expanded) return expanded.some((k) => hay.includes(k));
    return false;
  }

  function renderCatalog() {
    if (!gridEl) return;
    const q = (searchEl?.value || '').trim().toLowerCase();
    const filtered = showcaseItems.filter((it) => {
      if (activeCat === 'new') { if (!NEW_CATS.has(it.category)) return false; }
      else if (activeCat !== 'all' && it.category !== activeCat) return false;
      return matchesQuery(it, q);
    });

    gridEl.innerHTML = '';
    if (emptyEl) emptyEl.hidden = filtered.length > 0;

    for (const it of filtered) {
      const card = document.createElement('article');
      card.className = 'wp-card';
      card.innerHTML = `
        <div class="wp-thumb">
          <img src="${it.thumb}" alt="${it.title.replace(/"/g, '&quot;')}" loading="lazy" />
          <span class="badge-live">LIVE HTML</span>
          <span class="badge-res">${it.res}</span>
        </div>
        <div class="wp-info">
          <h3 class="wp-title" title="${it.title.replace(/"/g, '&quot;')}">${it.title}</h3>
          <div class="wp-meta">
            <span class="pill-fx">${it.model}</span>
            <span>${it.sizeMB} MB</span>
          </div>
        </div>
      `;
      card.addEventListener('click', () => openModal(it));
      gridEl.appendChild(card);
    }
  }

  document.querySelectorAll('#catalogFilters .chip').forEach((chip) => {
    chip.addEventListener('click', () => {
      document.querySelectorAll('#catalogFilters .chip').forEach((c) => c.classList.remove('active'));
      chip.classList.add('active');
      activeCat = chip.dataset.cat || 'all';
      renderCatalog();
    });
  });

  if (searchEl) {
    searchEl.addEventListener('input', renderCatalog);
  }

  fetch('showcase_data.json')
    .then((r) => r.json())
    .then((data) => {
      if (data.totalWallpapers) {
        const st = document.getElementById('statTotal');
        if (st) st.textContent = Number(data.totalWallpapers).toLocaleString();
      }
      if (data.zipMB) {
        ['heroZipSize', 'statZip', 'installZipSize'].forEach((id) => {
          const el = document.getElementById(id);
          if (el) el.textContent = data.zipMB;
        });
      }
      showcaseItems = data.showcase || [];
      renderCatalog();

      if (seriesEl && Array.isArray(data.categories)) {
        seriesEl.innerHTML = data.categories
          .map((c) => `<span class="series-tag">${c.name}<b>${c.count}</b></span>`)
          .join('');
      }
    })
    .catch(() => {});
})();
