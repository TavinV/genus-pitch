(() => {
  const stage = document.getElementById('stage');
  const slides = [...document.querySelectorAll('.slide')];
  const MAIN = window.DECK.main;
  const sweep = document.getElementById('sweep');
  const params = new URLSearchParams(location.search);
  const instant = params.has('instant');
  if (instant) document.documentElement.classList.add('instant');
  let cur = 0, step = 0, started = null, presenter = null, idleT;

  const fit = () => {
    const k = Math.min(innerWidth / 1920, innerHeight / 1080);
    stage.style.transform = `scale(${k}) translate(-960px,-540px)`;
  };
  addEventListener('resize', fit); fit();

  /* ---------- gráficos gerados ---------- */
  const NS = 'http://www.w3.org/2000/svg';
  const make = (parent, tag, attrs, style) => {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    if (style) e.style.cssText = style;
    parent.appendChild(e);
  };
  // 380 pontos = 3,8 milhões (1 ponto = 10 mil)
  const dots = document.getElementById('dots');
  for (let i = 0; i < 380; i++) {
    const c = i % 19, r = Math.floor(i / 19);
    make(dots, 'circle', { cx: 12 + c * 33, cy: 12 + r * 35, r: 8.5 }, `transition-delay:${((c + r) * 0.035 + ((i * 7) % 11) * 0.012).toFixed(3)}s`);
  }
  // 1.000 quadrados = 1.000 requisições (50 x 20)
  const burst = document.getElementById('burst');
  for (let i = 0; i < 1000; i++) {
    const c = i % 40, r = Math.floor(i / 40);
    make(burst, 'rect', { x: c * 27.2, y: r * 23.9, width: 20, height: 17, rx: 4 }, `--d:${((c * 0.012) + ((i * 13) % 29) * 0.006 + (instant ? 0 : r * 0.004)).toFixed(3)}s`);
  }

  /* ---------- contadores ---------- */
  const fmt = (v, d) => v.toLocaleString('pt-BR', { minimumFractionDigits: d, maximumFractionDigits: d });
  function tween(el, from, to, dec, dur, delay = 0) {
    cancelAnimationFrame(el._raf); clearTimeout(el._to);
    if (instant) { el.textContent = fmt(to, dec); return; }
    el.textContent = fmt(from, dec);
    el._to = setTimeout(() => {
      const t0 = performance.now();
      const f = (t) => {
        const p = Math.min(1, (t - t0) / dur);
        el.textContent = fmt(from + (to - from) * (1 - Math.pow(1 - p, 3.2)), dec);
        if (p < 1) el._raf = requestAnimationFrame(f);
      };
      el._raf = requestAnimationFrame(f);
    }, delay);
  }
  function counters(slide) {
    slide.querySelectorAll('[data-count]').forEach((el) => {
      const host = el.closest('[data-step]');
      const visible = !host || host.classList.contains('on');
      if (visible && !el._on) { el._on = true; tween(el, 0, +el.dataset.count, +el.dataset.dec, +(el.dataset.dur || 1300), 150); }
      if (!visible) { el._on = false; cancelAnimationFrame(el._raf); clearTimeout(el._to); el.textContent = fmt(0, +el.dataset.dec); }
    });
  }

  /* ---------- planos: total acumulado ---------- */
  const TOTAL = { 1: 49, 2: 49, 3: 69, 4: 84, 5: 99, 6: 119, 7: 119, 8: 119 };
  let shownTotal = 49;
  function plans(slide) {
    const el = slide.querySelector('#total');
    const v = TOTAL[step] || 49;
    if (v !== shownTotal) tween(el, shownTotal, v, 0, 700);
    else if (instant) el.textContent = v;
    shownTotal = v;
    const filled = step < 1 ? 0 : step < 3 ? 1 : Math.min(5, step - 1);
    slide.querySelectorAll('.meter i').forEach((m, i) => m.classList.toggle('f', i < filled));
    slide.querySelector('[data-plan-label]').textContent = step >= 6 ? 'Plano Completo' : step >= 3 ? 'Relógio + módulos' : 'Plano Relógio';
  }

  function apply(slide) {
    for (let n = 1; n <= 12; n++) slide.classList.toggle('s' + n, step >= n);
    slide.querySelectorAll('[data-step]').forEach((e) => {
      e.classList.toggle('on', step >= +e.dataset.step);
      e.classList.toggle('off', !!e.dataset.until && step >= +e.dataset.until);
    });
    slide.querySelectorAll('[data-line]').forEach((e) => e.classList.toggle('on', step >= +e.dataset.line));
    slide.querySelectorAll('[data-gone]').forEach((e) => {
      const gone = step >= +e.dataset.gone;
      e.style.opacity = gone ? 0 : ''; e.style.transform = gone ? 'translateY(-26px)' : '';
    });
    slide.querySelectorAll('[data-shot]').forEach((e) => {
      // plataforma: passos 2..6 mostram a tela do módulo; o resto, a visão geral
      const k = e.dataset.shot;
      const idx = step >= 2 && step <= 6 ? String(step) : step >= 7 ? '0,1' : '0,1';
      e.classList.toggle('cur', k === idx);
    });
    slide.querySelectorAll('.playbox').forEach((p) => {
      const on = step >= +p.dataset.play;
      if (on !== p.classList.contains('play')) p.classList.toggle('play', on);
    });
    counters(slide);
    if (slide.id === 'planos') plans(slide);
  }

  // data-shot dos módulos: 2,3,4,5,6
  document.querySelectorAll('#plataforma [data-shot]').forEach((e, i) => { e.dataset.shot = i === 0 ? '0,1' : String(i + 1); });

  function go(i, s, { animate = true } = {}) {
    i = Math.max(0, Math.min(slides.length - 1, i));
    const changed = i !== cur || !slides[i].classList.contains('active');
    cur = i; step = Math.max(0, Math.min(+slides[i].dataset.steps, s));
    if (changed) {
      slides.forEach((el, j) => {
        el.classList.toggle('past', j < i);
        if (j !== i) {
          el.classList.remove('active');
          el.querySelectorAll('[data-count]').forEach((c) => { c._on = false; });
        }
      });
      const el = slides[i];
      // aplica o estado antes de mostrar, para o passo 0 animar a partir do zero
      const keep = step; step = 0; apply(el); void el.offsetWidth; step = keep;
      el.classList.add('active');
      if (animate && !instant) { sweep.classList.remove('go'); void sweep.offsetWidth; sweep.classList.add('go'); }
    }
    apply(slides[i]);
    history.replaceState(null, '', `${location.search}#${i}.${step}`);
    notes();
  }
  const next = () => {
    if (!started && !instant) started = Date.now();
    if (step < +slides[cur].dataset.steps) go(cur, step + 1);
    else if (cur < MAIN - 1) go(cur + 1, 0);
  };
  const prev = () => {
    if (cur >= MAIN) return go(MAIN - 1, 99);
    if (step > 0) go(cur, step - 1);
    else if (cur > 0) go(cur - 1, 99);
  };

  /* ---------- modo apresentador ---------- */
  function notes() {
    if (!presenter || presenter.closed) return;
    const S = window.DECK.slides, s = S[cur];
    const d = presenter.document;
    const nextLine = step < s.steps ? s.notes[step + 1] : (S[cur + 1] && cur < MAIN - 1 ? S[cur + 1].notes[0] : '—');
    d.getElementById('pos').textContent = cur < MAIN ? `Slide ${cur + 1}/${MAIN} · clique ${step}/${s.steps} · alvo ${s.time}` : 'Apoio';
    d.getElementById('now').textContent = s.notes[step];
    d.getElementById('nxt').textContent = nextLine;
  }
  function openPresenter() {
    presenter = open('', 'genus-apresentador', 'width=900,height=620');
    if (!presenter) return;
    presenter.document.open();
    presenter.document.write('<!doctype html><meta charset="utf-8"><title>Genus · apresentador</title><body style="margin:0;background:#081a33;color:#fff;font-family:system-ui;padding:34px"><div style="display:flex;justify-content:space-between;color:#8aa9cf;font-size:18px"><span id="pos"></span><span id="tm" style="font-size:44px;color:#dbff00;font-variant-numeric:tabular-nums">0:00</span></div><p style="color:#9aa7b6;margin:20px 0 6px">FALE AGORA</p><p id="now" style="font-size:31px;line-height:1.4;margin:0"></p><p style="color:#9aa7b6;margin:34px 0 6px">DEPOIS DO PRÓXIMO CLIQUE</p><p id="nxt" style="font-size:23px;line-height:1.4;color:#c9d6e8;margin:0"></p></body>');
    presenter.document.close();
    presenter.addEventListener('keydown', key);
    notes();
  }
  setInterval(() => {
    if (!presenter || presenter.closed) return;
    const t = started ? Math.floor((Date.now() - started) / 1000) : 0;
    const el = presenter.document.getElementById('tm');
    el.textContent = `${Math.floor(t / 60)}:${String(t % 60).padStart(2, '0')}`;
    el.style.color = t > 330 ? '#ff7a6b' : '#dbff00';
  }, 500);

  /* ---------- teclado, passador e mouse ---------- */
  const help = document.getElementById('help'), black = document.getElementById('black');
  function key(e) {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    const k = e.key;
    if (['ArrowRight', 'ArrowDown', 'PageDown', ' ', 'Enter'].includes(k)) { e.preventDefault(); black.classList.remove('on'); next(); }
    else if (['ArrowLeft', 'ArrowUp', 'PageUp', 'Backspace'].includes(k)) { e.preventDefault(); prev(); }
    else if (k === 'Home') { started = null; go(0, 0); }
    else if (k === 'End') go(MAIN - 1, 0);
    else if (k === 'f' || k === 'F') document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen();
    else if (k === 'n' || k === 'N') openPresenter();
    else if (k === 'b' || k === 'B' || k === '.') black.classList.toggle('on');
    else if (k === 'h' || k === 'H' || k === '?') help.classList.toggle('on');
    else if (k === 'q' || k === 'Q') go(cur >= MAIN && cur < slides.length - 1 ? cur + 1 : MAIN, 0);
    else if (k === 'Escape') { help.classList.remove('on'); if (cur >= MAIN) go(MAIN - 1, 0); }
    else if (cur >= MAIN && /^[1-9]$/.test(k) && MAIN + +k - 1 < slides.length) go(MAIN + +k - 1, 0);
  }
  addEventListener('keydown', key);
  stage.addEventListener('click', next);
  stage.addEventListener('contextmenu', (e) => { e.preventDefault(); prev(); });
  addEventListener('mousemove', () => { document.body.classList.remove('idle'); clearTimeout(idleT); idleT = setTimeout(() => document.body.classList.add('idle'), 1800); });

  window.deck = { go, next, prev, slides: () => slides.map((s) => +s.dataset.steps), main: MAIN };
  const h = location.hash.slice(1).split('.').map(Number);
  document.fonts.ready.then(() => go(h[0] || 0, h[1] || 0, { animate: false }));
})();
