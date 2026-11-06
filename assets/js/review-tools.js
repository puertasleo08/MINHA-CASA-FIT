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
    const L = 84, R = 584, T = 24, B = 196;
    const valores = de ? precos.concat(de) : precos;
    let lo = Math.min(...valores), hi = Math.max(...valores);
    const folga = Math.max((hi - lo) * 0.15, hi * 0.03);
    lo -= folga; hi += folga;
    const bruto = (hi - lo) / 4;
    const mag = Math.pow(10, Math.floor(Math.log10(bruto)));
    const passo = [1, 2, 2.5, 5, 10].map((m) => m * mag).find((s) => s >= bruto);
    lo = Math.floor(lo / passo) * passo;
    hi = Math.ceil(hi / passo) * passo;
    const t0 = Date.parse(primeiro.data), t1 = Date.parse(atual.data);
    const y = (v) => B - ((v - lo) / (hi - lo)) * (B - T);
    const x = (iso) => L + 8 + ((Date.parse(iso) - t0) / (t1 - t0)) * (R - L - 16);
    const pts = t1 > t0
      ? pontos.map((p) => [x(p.data), y(p.preco), p.preco])
      : [[L + 8, y(atual.preco), atual.preco], [R - 8, y(atual.preco), atual.preco]];
    const fim = pts[pts.length - 1];
    const linha = pts.map((p) => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ');
    const font = 'font-family="Inter, sans-serif"';
    const gid = 'hist-area-' + idx;

    let svg = '<svg viewBox="0 0 600 240" class="h-auto w-full" role="img" aria-label="Histórico de preço no Mercado Livre: ' +
      pontos.length + (pontos.length === 1 ? ' verificação' : ' verificações') + ' de ' + ddmm(primeiro.data) + ' a ' + ddmm(atual.data) +
      '; preço atual ' + money(atual.preco) + '; menor preço registrado ' + money(minimo) + (de ? '; preço de tabela ' + money(de) : '') + '">' +
      '<defs><linearGradient id="' + gid + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#10B981" stop-opacity=".3"/><stop offset="100%" stop-color="#10B981" stop-opacity="0"/></linearGradient></defs>';
    for (let v = lo; v <= hi + passo / 2; v += passo) {
      const yy = y(v).toFixed(1);
      svg += '<line x1="' + L + '" y1="' + yy + '" x2="' + R + '" y2="' + yy + '" stroke="rgba(15,23,42,.11)"/>' +
        '<text x="' + (L - 6) + '" y="' + (+yy + 4) + '" fill="#64748B" font-size="12" ' + font + ' text-anchor="end">R$ ' + Math.round(v).toLocaleString('pt-BR') + '</text>';
    }
    if (de) {
      const yd = y(de).toFixed(1);
      svg += '<line x1="' + (L + 8) + '" y1="' + yd + '" x2="' + (R - 8) + '" y2="' + yd + '" stroke="#64748B" stroke-width="1.5" stroke-dasharray="6 6"/>' +
        '<text x="' + (L + 14) + '" y="' + (+yd - 7) + '" fill="#64748B" font-size="13" font-weight="700" ' + font + '>De ' + money(de) + ' no anúncio</text>';
    }
    svg += '<polygon fill="url(#' + gid + ')" points="' + linha + ' ' + fim[0].toFixed(1) + ',' + B + ' ' + pts[0][0].toFixed(1) + ',' + B + '"/>' +
      '<polyline fill="none" stroke="#10B981" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" points="' + linha + '"/>';
    pts.slice(0, -1).forEach((p) => {
      svg += '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="4.5" fill="' + (p[2] === minimo ? '#0284C7' : '#10B981') + '"/>';
    });
    svg += '<circle cx="' + fim[0].toFixed(1) + '" cy="' + fim[1].toFixed(1) + '" r="11" fill="#10B981" fill-opacity=".25"/>' +
      '<circle cx="' + fim[0].toFixed(1) + '" cy="' + fim[1].toFixed(1) + '" r="6" fill="#10B981" stroke="#fff" stroke-width="2"/>' +
      '<text x="' + (fim[0] - 14).toFixed(1) + '" y="' + (fim[1] - 14).toFixed(1) + '" fill="#047857" font-size="18" font-weight="800" ' + font + ' text-anchor="end">' + money(atual.preco) + '</text>' +
      '<text x="' + (L + 8) + '" y="222" fill="#64748B" font-size="13" ' + font + '>' + ddmm(primeiro.data) + ' · início</text>' +
      '<text x="' + (R - 8) + '" y="222" fill="#047857" font-size="13" font-weight="700" ' + font + ' text-anchor="end">' + ddmm(atual.data) + ' · última verificação</text>' +
      '</svg>';
    grafico.innerHTML = svg;
  });

  // Barras de nota por critério: <div data-score="8.7"> recebe largura proporcional (0–10)
  document.querySelectorAll('[data-score]').forEach((bar) => {
    const v = num(bar.dataset.score, 0);
    bar.style.width = Math.min(100, Math.max(0, v * 10)) + '%';
  });
})();
