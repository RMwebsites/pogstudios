(() => {
  const html = document.documentElement;
  const qs = (s, r = document) => r.querySelector(s);
  const qsa = (s, r = document) => [...r.querySelectorAll(s)];
  const still = /[?&]still\b/.test(location.search);
  if (still) html.classList.add('still');

  /* language */
  const titles = { pt: document.title, en: html.dataset.titleEn || document.title };
  function setLang(l) {
    html.dataset.lang = l; html.lang = l === 'pt' ? 'pt-PT' : 'en';
    document.title = titles[l];
    qsa('[data-lang-label]').forEach(b => b.firstChild.textContent = l.toUpperCase());
    qsa('[data-ph-pt]').forEach(i => i.placeholder = i.dataset['ph' + (l === 'pt' ? 'Pt' : 'En')]);
    try { localStorage.setItem('pz-lang', l); } catch (e) {}
    fitAll();
  }
  const urlLang = (location.search.match(/[?&]lang=(pt|en)/) || [])[1];
  let saved = null; try { saved = localStorage.getItem('pz-lang'); } catch (e) {}
  qsa('[data-lang-toggle]').forEach(b => b.addEventListener('click', () => setLang(html.dataset.lang === 'pt' ? 'en' : 'pt')));

  /* fit giant words to their box */
  function fitAll() {
    qsa('.fit').forEach(el => {
      const box = el.closest('.fitbox') || el.parentElement;
      const target = box.clientWidth * (parseFloat(el.dataset.w) || 1);
      if (!target || el.offsetParent === null) return;
      el.style.fontSize = '100px';
      const w = el.getBoundingClientRect().width;
      if (w) el.style.fontSize = (100 * target / w).toFixed(2) + 'px';
    });
  }

  /* header + menu */
  const top = qs('.top');
  const onScroll = () => top && !still && top.classList.toggle('scrolled', scrollY > 10);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  const menu = qs('.menu');
  qsa('[data-menu]').forEach(b => b.addEventListener('click', () => {
    const open = !menu.classList.contains('open');
    menu.classList.toggle('open', open);
    qsa('[data-menu]').forEach(x => x.setAttribute('aria-expanded', open));
    document.body.style.overflow = open ? 'hidden' : '';
  }));
  addEventListener('keydown', e => { if (e.key === 'Escape' && menu && menu.classList.contains('open')) qs('[data-menu]').click(); });

  /* carousels */
  qsa('[data-carousel]').forEach(c => {
    const track = qs('[data-track]', c);
    const items = track.children.length;
    const per = () => parseInt(getComputedStyle(c).getPropertyValue('--per')) || 1;
    let i = 0;
    const dots = qs('.dots', c);
    if (dots) for (let k = 0; k < items; k++) {
      const d = document.createElement('button');
      d.setAttribute('aria-label', 'Slide ' + (k + 1));
      d.addEventListener('click', () => go(k));
      dots.appendChild(d);
    }
    function go(n) {
      const max = Math.max(0, items - per());
      i = n < 0 ? max : n > max ? 0 : n;
      track.style.transform = `translateX(${-i * (100 / per())}%)`;
      if (dots) [...dots.children].forEach((d, k) => d.classList.toggle('on', k === i));
    }
    qsa('[data-prev]', c).forEach(b => b.addEventListener('click', () => { go(i - 1); reset(); }));
    qsa('[data-next]', c).forEach(b => b.addEventListener('click', () => { go(i + 1); reset(); }));
    let t; const auto = c.hasAttribute('data-auto') && !still && !matchMedia('(prefers-reduced-motion: reduce)').matches;
    function reset() { if (!auto) return; clearInterval(t); t = setInterval(() => go(i + 1), 5200); }
    go(0); reset();
  });

  /* reveal */
  const io = 'IntersectionObserver' in window && !still ? new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { rootMargin: '0px 0px -8% 0px' }) : null;
  qsa('.rv, .draw').forEach(el => io ? io.observe(el) : el.classList.add('in'));
  qsa('.draw path').forEach(p => { try { p.style.setProperty('--len', Math.ceil(p.getTotalLength())); } catch (e) {} });

  /* contact form: open the mail client with the message */
  const f = qs('form[data-mail]');
  if (f) f.addEventListener('submit', e => {
    e.preventDefault();
    const d = new FormData(f);
    const body = `${d.get('msg') || ''}\n\n${d.get('name') || ''}\n${d.get('email') || ''}\n${d.get('type') || ''}`;
    location.href = `mailto:${f.dataset.mail}?subject=${encodeURIComponent('Projeto: ' + (d.get('type') || 'website'))}&body=${encodeURIComponent(body)}`;
  });

  const start = () => {
    setLang(urlLang || saved || 'pt');
    requestAnimationFrame(() => requestAnimationFrame(() => {
      html.classList.add('ready');
      const at = (location.search.match(/[?&]at=([\w-]+)/) || [])[1];
      const el = at && document.getElementById(at);
      if (el && still) { let n = el.previousElementSibling; while (n) { n.style.display = 'none'; n = n.previousElementSibling; } fitAll(); }
    }));
  };
  let started = false;
  const go = () => { if (!started) { started = true; start(); } else fitAll(); };
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(go);
  setTimeout(() => { if (!started) go(); }, 1200);
  if (document.fonts) document.fonts.addEventListener && document.fonts.addEventListener('loadingdone', fitAll);
  addEventListener('resize', fitAll);
})();
