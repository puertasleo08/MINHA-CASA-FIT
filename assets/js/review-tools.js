/**
 * Ferramentas das reviews da Minha Casa Fit, configuradas por atributos data-*.
 *
 * Verificador de espaço:
 *   <div data-space-checker data-produto="slug"
 *        data-comprimento="190" data-largura="80" data-altura="140"   (cm, medidas do produto)
 *        data-plataforma="20"                                          (cm, altura de onde o usuário pisa; 0 se não houver)
 *        data-folga-tras="200" data-folga-lados="50" data-folga-frente="0">
 *
 * Calculadora academia x casa:
 *   <div data-gym-calc data-price="3999" data-produto="slug">
 *
 * Histórico de preço (um ponto por verificação, data ISO e preço em reais):
 *   <div data-price-history data-preco-de="4599"
 *        data-pontos='[{"data":"2026-11-06","preco":3999}]'>
 */
(function () {
  const brl = (v) => (v < 0 ? '-' : '') + 'R$ ' + Math.abs(Math.round(v)).toLocaleString('pt-BR');
  const num = (el, fallback) => {
    const v = parseFloat(String(el && el.value !== undefined ? el.value : el).replace(',', '.'));
    return isFinite(v) ? v : fallback;
  };
  const track = (name, params) => {
    (window.dataLayer = window.dataLayer || []).push(Object.assign({ event: name }, params));
  };
  const debounce = (fn, ms) => {
    let t;
    return (...args) => { clearTimeout(t); t = setTimeout(() => fn(...args), ms); };
  };

  document.querySelectorAll('[data-space-checker]').forEach((root) => {
    const d = root.dataset;
    const prod = {
      c: num(d.comprimento, 0),
      l: num(d.largura, 0),
      a: num(d.altura, 0),
      plataforma: num(d.plataforma, 0),
      tras: num(d.folgaTras, 0),
      lados: num(d.folgaLados, 0),
      frente: num(d.folgaFrente, 0)
    };
    const precisaC = prod.c + prod.tras + prod.frente;
    const precisaL = prod.l + prod.lados * 2;
    const q = (name) => root.querySelector('[data-space="' + name + '"]');
    const inputs = ['comodo-c', 'comodo-l', 'pe-direito', 'usuario'].map(q);
    const status = q('status');
    const detalhe = q('detalhe');
    const planta = q('planta');
    const sendGa = debounce((ok) => track('verificar_espaco', { produto: d.produto || '', resultado: ok }), 1500);

    function desenhar(comodoC, comodoL, girar) {
      const W = 320, H = 220, pad = 16;
      const roomW = girar ? comodoL : comodoC;
      const roomH = girar ? comodoC : comodoL;
      const s = Math.min((W - pad * 2) / Math.max(roomW, precisaC), (H - pad * 2) / Math.max(roomH, precisaL));
      const rx = pad, ry = pad;
      const zonaW = precisaC * s, zonaH = precisaL * s;
      const zx = rx + 4, zy = ry + 4;
      const px = zx + prod.frente * s, py = zy + prod.lados * s;
      planta.innerHTML =
        '<svg viewBox="0 0 ' + W + ' ' + H + '" class="h-auto w-full" role="img" aria-label="Planta baixa: cômodo de ' + comodoC + ' por ' + comodoL + ' cm com a área necessária do equipamento">' +
        '<rect x="' + rx + '" y="' + ry + '" width="' + roomW * s + '" height="' + roomH * s + '" rx="6" fill="#F8FAFC" stroke="#94A3B8" stroke-width="2"/>' +
        '<rect x="' + zx + '" y="' + zy + '" width="' + zonaW + '" height="' + zonaH + '" rx="4" fill="rgba(255,153,0,0.12)" stroke="#EA580C" stroke-width="1.5" stroke-dasharray="5 4"/>' +
        '<rect x="' + px + '" y="' + py + '" width="' + prod.c * s + '" height="' + prod.l * s + '" rx="4" fill="#1E293B"/>' +
        '<text x="' + (px + (prod.c * s) / 2) + '" y="' + (py + (prod.l * s) / 2 + 4) + '" fill="#fff" font-size="11" font-weight="700" font-family="Inter, sans-serif" text-anchor="middle">Equipamento</text>' +
        '<text x="' + (zx + zonaW - 4) + '" y="' + (zy + zonaH - 6) + '" fill="#9A3412" font-size="10" font-weight="700" font-family="Inter, sans-serif" text-anchor="end">área de segurança</text>' +
        '</svg>';
    }

    function calc(fromUser) {
      const comodoC = num(inputs[0], 0);
      const comodoL = num(inputs[1], 0);
      const peDireito = num(inputs[2], 0);
      const usuario = num(inputs[3], 0);
      const cabeReto = comodoC >= precisaC && comodoL >= precisaL;
      const cabeGirado = comodoL >= precisaC && comodoC >= precisaL;
      const cabePiso = cabeReto || cabeGirado;
      const tetoNecessario = Math.max(prod.a + 10, usuario ? usuario + prod.plataforma + 15 : 0);
      const cabeTeto = !peDireito || !tetoNecessario || peDireito >= tetoNecessario;
      const sobra = cabePiso
        ? Math.min(cabeReto ? comodoC - precisaC : comodoL - precisaC, cabeReto ? comodoL - precisaL : comodoC - precisaL)
        : 0;

      let cls, msg;
      if (!cabePiso) {
        cls = 'border-rose-200 bg-rose-50 text-rose-700';
        msg = '❌ Não cabe com a área de segurança recomendada';
      } else if (!cabeTeto) {
        cls = 'border-rose-200 bg-rose-50 text-rose-700';
        msg = '❌ Cabe no piso, mas o pé-direito fica baixo';
      } else if (sobra < 20) {
        cls = 'border-amber-200 bg-amber-50 text-amber-800';
        msg = '⚠️ Cabe, mas fica no limite';
      } else {
        cls = 'border-emerald-200 bg-emerald-50 text-emerald-700';
        msg = '✅ Cabe com folga no seu cômodo';
      }
      status.className = 'rounded-xl border px-4 py-3 text-center text-sm font-black uppercase tracking-wide ' + cls;
      status.textContent = msg;
      detalhe.innerHTML =
        'Área necessária: <strong class="text-ink">' + precisaC + ' × ' + precisaL + ' cm</strong> (' + (precisaC * precisaL / 10000).toFixed(1).replace('.', ',') + ' m²)' +
        (tetoNecessario ? ' · pé-direito mínimo estimado: <strong class="text-ink">' + tetoNecessario + ' cm</strong>' : '') +
        (cabePiso && !cabeReto ? ' · <strong class="text-ink">gire o equipamento</strong> para caber' : '');
      if (planta && comodoC && comodoL) desenhar(comodoC, comodoL, !cabeReto && cabeGirado);
      if (fromUser) sendGa(cabePiso && cabeTeto ? (sobra < 20 ? 'limite' : 'cabe') : 'nao_cabe');
    }

    inputs.forEach((el) => el && el.addEventListener('input', () => calc(true)));
    calc(false);
  });

  document.querySelectorAll('[data-gym-calc]').forEach((root) => {
    const q = (name) => root.querySelector('[data-gym="' + name + '"]');
    const mensalidade = q('mensalidade');
    const pessoas = q('pessoas');
    const transporte = q('transporte');
    const sendGa = debounce((p) => track('calculadora_academia', p), 1500);

    function calc(fromUser) {
      const price = num(root.dataset.price, 0);
      const m = num(mensalidade, 0);
      const p = Math.max(1, num(pessoas, 1));
      const t = num(transporte, 0);
      const eco = m * p + t;
      const meses = eco > 0 ? price / eco : Infinity;
      const n = Math.max(1, Math.ceil(meses));
      q('pessoas-out').textContent = p + (p === 1 ? ' pessoa' : ' pessoas');
      q('eco-mes').textContent = brl(eco);
      q('eco-ano').textContent = brl(eco * 12);
      q('eco-2anos').textContent = brl(eco * 24 - price);
      q('meses').textContent = isFinite(meses) ? (n === 1 ? '1 mês' : n + ' meses') : '—';
      const bar = q('bar');
      bar.style.width = isFinite(meses) ? Math.min(100, Math.max(6, (12 / meses) * 100)) + '%' : '0%';
      const out = q('conclusao');
      if (!isFinite(meses)) out.textContent = 'Informe quanto você gasta com academia para ver a comparação.';
      else if (meses <= 12) out.textContent = '🟢 Em ' + n + (n === 1 ? ' mês' : ' meses') + ' o equipamento se paga só com a mensalidade que deixa de existir.';
      else if (meses <= 24) out.textContent = '🟡 O equipamento se paga em cerca de ' + n + ' meses. A partir daí, é economia.';
      else out.textContent = 'O retorno passa de 2 anos. Vale mais pela conveniência de treinar em casa do que pela economia.';
      if (fromUser) sendGa({ produto: root.dataset.produto || '', mensalidade: m, pessoas: p, meses_retorno: isFinite(meses) ? n : 0 });
    }

    [mensalidade, pessoas, transporte].forEach((el) => el && el.addEventListener('input', () => calc(true)));
    calc(false);
  });

  const money = (v) => v.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL', minimumFractionDigits: v % 1 ? 2 : 0 });
  const ddmm = (iso) => iso.slice(8, 10) + '/' + iso.slice(5, 7);

  function buildMonotonePath(pts) {
    const n = pts.length;
    if (n < 2) return '';
    if (n === 2) {
      const dx = pts[1].x - pts[0].x;
      return 'M ' + pts[0].x.toFixed(1) + ',' + pts[0].y.toFixed(1) +
             ' C ' + (pts[0].x + dx / 3).toFixed(1) + ',' + pts[0].y.toFixed(1) +
             ' ' + (pts[1].x - dx / 3).toFixed(1) + ',' + pts[1].y.toFixed(1) +
             ' ' + pts[1].x.toFixed(1) + ',' + pts[1].y.toFixed(1);
    }
    const deltas = [];
    const dxs = [];
    for (let i = 0; i < n - 1; i++) {
      const dx = pts[i + 1].x - pts[i].x;
      const dy = pts[i + 1].y - pts[i].y;
      dxs.push(dx);
      deltas.push(dx !== 0 ? dy / dx : 0);
    }
    const m = new Array(n).fill(0);
    m[0] = deltas[0];
    m[n - 1] = deltas[n - 2];
    for (let i = 1; i < n - 1; i++) {
      m[i] = (deltas[i - 1] + deltas[i]) / 2;
    }
    for (let i = 0; i < n - 1; i++) {
      if (deltas[i] === 0) {
        m[i] = 0;
        m[i + 1] = 0;
      } else {
        const alpha = m[i] / deltas[i];
        const beta = m[i + 1] / deltas[i];
        const dist = alpha * alpha + beta * beta;
        if (dist > 9) {
          const tau = 3 / Math.sqrt(dist);
          m[i] = tau * alpha * deltas[i];
          m[i + 1] = tau * beta * deltas[i];
        }
      }
    }
    let d = 'M ' + pts[0].x.toFixed(1) + ',' + pts[0].y.toFixed(1);
    for (let i = 0; i < n - 1; i++) {
      const dx = dxs[i];
      const cp1x = pts[i].x + dx / 3;
      const cp1y = pts[i].y + (m[i] * dx) / 3;
      const cp2x = pts[i + 1].x - dx / 3;
      const cp2y = pts[i + 1].y - (m[i + 1] * dx) / 3;
      d += ' C ' + cp1x.toFixed(1) + ',' + cp1y.toFixed(1) +
           ' ' + cp2x.toFixed(1) + ',' + cp2y.toFixed(1) +
           ' ' + pts[i + 1].x.toFixed(1) + ',' + pts[i + 1].y.toFixed(1);
    }
    return d;
  }

  document.querySelectorAll('[data-price-history]').forEach((root, idx) => {
    const q = (name) => root.querySelector('[data-hist="' + name + '"]');
    const set = (name, text) => { const el = q(name); if (el) el.textContent = text; };
    let pontos;
    try { pontos = JSON.parse(root.dataset.pontos || '[]'); } catch (e) { pontos = []; }
    pontos = pontos
      .filter((p) => p && /^\d{4}-\d{2}-\d{2}$/.test(p.data) && isFinite(p.preco) && p.preco > 0)
      .sort((a, b) => a.data.localeCompare(b.data));
    if (!pontos.length) return;

    const precos = pontos.map((p) => p.preco);
    const primeiro = pontos[0];
    const atual = pontos[pontos.length - 1];
    const minimo = Math.min(...precos);
    const de = num(root.dataset.precoDe, 0);

    set('inicio', ddmm(primeiro.data) + '/' + primeiro.data.slice(0, 4));
    set('atual', money(atual.preco));
    set('atual-data', ddmm(atual.data));
    set('minimo', money(minimo));
    set('de', de ? money(de) : '—');

    const selo = q('selo');
    if (selo) {
      const acima = Math.round(((atual.preco - minimo) / minimo) * 100);
      let cls, txt;
      if (pontos.length < 2) { cls = 'border-slate-200 bg-slate-50 text-brand-muted'; txt = 'Monitoramento iniciado'; }
      else if (acima <= 0) { cls = 'border-emerald-200 bg-emerald-50 text-emerald-700'; txt = '🟢 Menor preço registrado'; }
      else if (acima <= 5) { cls = 'border-amber-200 bg-amber-50 text-amber-800'; txt = '🟡 ' + acima + '% acima do menor preço'; }
      else { cls = 'border-rose-200 bg-rose-50 text-rose-700'; txt = '🔴 ' + acima + '% acima do menor preço'; }
      selo.className = 'rounded-lg border px-3 py-1.5 text-xs font-bold ' + cls;
      selo.textContent = txt;
    }

    const grafico = q('grafico');
    if (!grafico) return;

    // Regra de cor: se o preço atual for menor ou igual ao inicial (queda de preço), verde (emerald). Se subiu, vermelho/laranja (rose).
    const quedaOuEstavel = atual.preco <= primeiro.preco;
    const color = quedaOuEstavel ? '#10B981' : '#F43F5E';
    const gid = 'hist-grad-' + idx;

    const L = 16, R = 584, T = 20, B = 145;
    const valores = de ? precos.concat(de) : precos;
    let lo = Math.min(...valores), hi = Math.max(...valores);
    if (hi === lo) {
      lo = lo * 0.9;
      hi = hi * 1.1;
    } else {
      const folga = (hi - lo) * 0.22;
      lo -= folga;
      hi += folga;
    }

    const t0 = Date.parse(primeiro.data), t1 = Date.parse(atual.data);
    const y = (v) => B - ((v - lo) / (hi - lo)) * (B - T);
    const x = (iso) => (t1 > t0 ? L + ((Date.parse(iso) - t0) / (t1 - t0)) * (R - L) : L + (R - L) / 2);

    const pts = pontos.length === 1
      ? [{ x: (L + R) / 2, y: (T + B) / 2, preco: atual.preco, data: atual.data }]
      : pontos.map((p) => ({ x: x(p.data), y: y(p.preco), preco: p.preco, data: p.data }));

    const fim = pts[pts.length - 1];

    let curvePath = '';
    let areaPath = '';
    if (pts.length === 1) {
      curvePath = 'M ' + L + ',' + pts[0].y.toFixed(1) + ' L ' + R + ',' + pts[0].y.toFixed(1);
      areaPath = curvePath + ' L ' + R + ',' + B + ' L ' + L + ',' + B + ' Z';
    } else {
      curvePath = buildMonotonePath(pts);
      areaPath = curvePath + ' L ' + fim.x.toFixed(1) + ',' + B + ' L ' + pts[0].x.toFixed(1) + ',' + B + ' Z';
    }

    let dotsHtml = '';
    if (pts.length > 1) {
      pts.slice(0, -1).forEach((p) => {
        dotsHtml += '<circle cx="' + p.x.toFixed(1) + '" cy="' + p.y.toFixed(1) + '" r="3.5" fill="#ffffff" stroke="' + color + '" stroke-width="2"/>';
      });
    }

    let deLineHtml = '';
    if (de) {
      const yd = y(de).toFixed(1);
      deLineHtml = '<line x1="' + L + '" y1="' + yd + '" x2="' + R + '" y2="' + yd + '" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="4 4" stroke-opacity="0.6"/>' +
        '<text x="' + (R - 4) + '" y="' + (+yd - 6) + '" fill="#94A3B8" font-size="11" font-weight="700" font-family="Inter, sans-serif" text-anchor="end">Tabela: ' + money(de) + '</text>';
    }

    grafico.innerHTML =
      '<div class="relative w-full overflow-hidden select-none" data-chart-wrap>' +
        '<div class="pointer-events-none absolute z-30 hidden -translate-x-1/2 -translate-y-full rounded-xl border border-slate-200/90 bg-white/95 px-3 py-1.5 shadow-lift backdrop-blur-md transition-all duration-75 text-center whitespace-nowrap" data-tt>' +
          '<div class="text-[10px] font-bold uppercase tracking-wider text-brand-dim" data-tt-date></div>' +
          '<div class="font-display text-sm font-black text-ink" data-tt-price></div>' +
          '<div class="mt-0.5 inline-block rounded-full px-2 py-0.5 text-[10px] font-extrabold" data-tt-diff></div>' +
        '</div>' +
        '<svg viewBox="0 0 600 160" class="h-auto w-full cursor-crosshair overflow-visible" role="img" aria-label="Histórico de preço">' +
          '<defs>' +
            '<linearGradient id="' + gid + '" x1="0" y1="0" x2="0" y2="1">' +
              '<stop offset="0%" stop-color="' + color + '" stop-opacity="0.32"/>' +
              '<stop offset="100%" stop-color="' + color + '" stop-opacity="0"/>' +
            '</linearGradient>' +
          '</defs>' +
          deLineHtml +
          '<path d="' + areaPath + '" fill="url(#' + gid + ')"/>' +
          '<path d="' + curvePath + '" fill="none" stroke="' + color + '" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>' +
          dotsHtml +
          '<line x1="0" y1="' + T + '" x2="0" y2="' + B + '" stroke="' + color + '" stroke-width="1.5" stroke-dasharray="3 3" opacity="0" class="pointer-events-none transition-opacity" data-tt-line/>' +
          '<g opacity="0" class="pointer-events-none transition-opacity" data-tt-dot>' +
            '<circle cx="0" cy="0" r="10" fill="' + color + '" fill-opacity="0.25"/>' +
            '<circle cx="0" cy="0" r="5" fill="' + color + '" stroke="#ffffff" stroke-width="2"/>' +
          '</g>' +
          '<g data-latest-beacon>' +
            '<circle cx="' + fim.x.toFixed(1) + '" cy="' + fim.y.toFixed(1) + '" r="10" fill="' + color + '" fill-opacity="0.25"/>' +
            '<circle cx="' + fim.x.toFixed(1) + '" cy="' + fim.y.toFixed(1) + '" r="5" fill="' + color + '" stroke="#ffffff" stroke-width="2"/>' +
          '</g>' +
        '</svg>' +
        '<div class="mt-2 flex items-center justify-between border-t border-slate-100 pt-2 text-[11px] text-brand-dim">' +
          '<span>Início: <strong>' + ddmm(primeiro.data) + '/' + primeiro.data.slice(0, 4) + '</strong> · ' + money(primeiro.preco) + '</span>' +
          '<span class="font-bold" style="color: ' + color + '">Última checagem: <strong>' + ddmm(atual.data) + '/' + atual.data.slice(0, 4) + '</strong> · ' + money(atual.preco) + '</span>' +
        '</div>' +
      '</div>';

    const wrap = grafico.querySelector('[data-chart-wrap]');
    if (!wrap) return;
    const svgEl = wrap.querySelector('svg');
    const ttEl = wrap.querySelector('[data-tt]');
    const ttDate = wrap.querySelector('[data-tt-date]');
    const ttPrice = wrap.querySelector('[data-tt-price]');
    const ttDiff = wrap.querySelector('[data-tt-diff]');
    const ttLine = wrap.querySelector('[data-tt-line]');
    const ttDot = wrap.querySelector('[data-tt-dot]');
    const latestBeacon = wrap.querySelector('[data-latest-beacon]');

    function onPointerMove(e) {
      if (!pts.length) return;
      const rect = svgEl.getBoundingClientRect();
      const clientX = e.touches ? e.touches[0].clientX : e.clientX;
      const clientY = e.touches ? e.touches[0].clientY : e.clientY;
      const relX = clientX - rect.left;
      if (relX < -10 || relX > rect.width + 10) {
        onPointerLeave();
        return;
      }
      const svgX = Math.max(L, Math.min(R, (relX / rect.width) * 600));

      let closest = pts[0];
      let minDist = Math.abs(pts[0].x - svgX);
      for (let i = 1; i < pts.length; i++) {
        const d = Math.abs(pts[i].x - svgX);
        if (d < minDist) {
          minDist = d;
          closest = pts[i];
        }
      }

      ttLine.setAttribute('x1', closest.x.toFixed(1));
      ttLine.setAttribute('x2', closest.x.toFixed(1));
      ttLine.setAttribute('opacity', '0.7');

      const circles = ttDot.querySelectorAll('circle');
      circles[0].setAttribute('cx', closest.x.toFixed(1));
      circles[0].setAttribute('cy', closest.y.toFixed(1));
      circles[1].setAttribute('cx', closest.x.toFixed(1));
      circles[1].setAttribute('cy', closest.y.toFixed(1));
      ttDot.setAttribute('opacity', '1');
      if (latestBeacon) latestBeacon.setAttribute('opacity', '0.3');

      const diffVal = closest.preco - primeiro.preco;
      const diffPct = ((diffVal / primeiro.preco) * 100).toFixed(1).replace('.', ',');
      const diffPrefix = diffVal > 0 ? '+' : '';
      const diffText = diffVal === 0 ? 'Preço de referência' : diffPrefix + money(diffVal) + ' (' + diffPrefix + diffPct + '%)';
      const isGood = diffVal <= 0;

      ttDate.textContent = ddmm(closest.data) + '/' + closest.data.slice(0, 4);
      ttPrice.textContent = money(closest.preco);
      ttDiff.textContent = diffText;
      ttDiff.className = 'mt-0.5 inline-block rounded-full px-2 py-0.5 text-[10px] font-extrabold ' +
        (isGood ? 'bg-emerald-100 text-emerald-800' : 'bg-rose-100 text-rose-800');

      const pixelX = (closest.x / 600) * rect.width;
      const pixelY = (closest.y / 160) * rect.height;
      ttEl.style.left = pixelX + 'px';
      ttEl.style.top = Math.max(0, pixelY - 8) + 'px';
      ttEl.classList.remove('hidden');
    }

    function onPointerLeave() {
      ttEl.classList.add('hidden');
      ttLine.setAttribute('opacity', '0');
      ttDot.setAttribute('opacity', '0');
      if (latestBeacon) latestBeacon.setAttribute('opacity', '1');
    }

    wrap.addEventListener('pointermove', onPointerMove);
    wrap.addEventListener('pointerleave', onPointerLeave);
    wrap.addEventListener('touchstart', onPointerMove, { passive: true });
    wrap.addEventListener('touchmove', onPointerMove, { passive: true });
    wrap.addEventListener('touchend', onPointerLeave);
  });

  // Barras de nota por critério: <div data-score="8.7"> recebe largura proporcional (0–10)
  document.querySelectorAll('[data-score]').forEach((bar) => {
    const v = num(bar.dataset.score, 0);
    bar.style.width = Math.min(100, Math.max(0, v * 10)) + '%';
  });
})();
