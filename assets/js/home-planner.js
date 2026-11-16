/**
 * Planejador da home: recomenda a categoria de equipamento a partir de
 * objetivo, espaço, faixa de investimento e sensibilidade a impacto.
 * Marcação: <form data-planner> com radios name="objetivo|espaco|orcamento|impacto"
 * e alvo [data-planner-result].
 */
(function () {
  const form = document.querySelector('[data-planner]');
  const out = document.querySelector('[data-planner-result]');
  if (!form || !out) return;

  // espaco: 1 = cabe em canto pequeno, 2 = pede área média, 3 = pede área ampla
  // custo: 1 = econômico, 2 = intermediário, 3 = premium (ponto de entrada da categoria)
  const CATEGORIAS = {
    esteira: {
      nome: 'Esteira ergométrica', url: '/melhores-esteiras-ergometricas', publicada: true, icone: '🏃',
      objetivos: { emagrecer: 3, condicionamento: 3, forca: 0, baixo_impacto: 0 },
      espaco: 2, custo: 2, impacto: true,
      porque: 'Corrida e caminhada são o cardio mais natural para queimar calorias e ganhar fôlego.'
    },
    eliptico: {
      nome: 'Elíptico (transport)', url: '/melhores-elipticos', publicada: false, icone: '🌀',
      objetivos: { emagrecer: 3, condicionamento: 2, forca: 1, baixo_impacto: 3 },
      espaco: 2, custo: 2, impacto: false,
      porque: 'Trabalha braços e pernas ao mesmo tempo com o pé sempre apoiado, sem impacto nos joelhos.'
    },
    bike: {
      nome: 'Bike de spinning', url: '/melhores-bikes-spinning', publicada: false, icone: '🚴',
      objetivos: { emagrecer: 3, condicionamento: 3, forca: 1, baixo_impacto: 2 },
      espaco: 1, custo: 1, impacto: false,
      porque: 'Cardio intenso em pouco espaço, com baixo impacto e investimento de entrada menor.'
    },
    estacao: {
      nome: 'Estação de musculação', url: '/melhores-estacoes-de-musculacao', publicada: false, icone: '🏋️',
      objetivos: { emagrecer: 1, condicionamento: 2, forca: 3, baixo_impacto: 1 },
      espaco: 3, custo: 3, impacto: false,
      porque: 'Reúne vários exercícios guiados num só aparelho, com carga controlada e mais segurança para treinar sozinho.'
    },
    halteres: {
      nome: 'Halteres e anilhas', url: '/melhores-halteres-e-anilhas', publicada: false, icone: '💪',
      objetivos: { emagrecer: 1, condicionamento: 2, forca: 3, baixo_impacto: 1 },
      espaco: 1, custo: 1, impacto: false,
      porque: 'O jeito mais versátil e compacto de começar a treinar força em casa e evoluir a carga aos poucos.'
    }
  };

  const valor = (name) => {
    const el = form.querySelector('input[name="' + name + '"]:checked');
    return el ? el.value : null;
  };

  function pontuar(r) {
    return Object.entries(CATEGORIAS).map(([id, c]) => {
      const motivos = [];
      let score = (c.objetivos[r.objetivo] || 0) * 2;
      if (c.espaco > r.espaco) { score -= 3 * (c.espaco - r.espaco); motivos.push('pede mais espaço do que você tem'); }
      if (c.custo > r.orcamento) { score -= 2 * (c.custo - r.orcamento); motivos.push('costuma passar da sua faixa de investimento'); }
      if (r.impacto === 'sim' && c.impacto) { score -= 3; motivos.push('tem impacto nas articulações'); }
      return { id, c, score, motivos };
    }).sort((a, b) => b.score - a.score);
  }

  function render(lista) {
    const [top, segundo] = lista;
    const ctaPrincipal = top.c.publicada
      ? '<a href="' + top.c.url + '" class="mt-5 inline-flex h-12 w-full items-center justify-center gap-2 rounded-xl bg-brand-gradient px-6 font-extrabold text-ink shadow-cta transition hover:brightness-105">Ver o ranking de ' + top.c.nome.toLowerCase() + ' →</a>'
      : '<div class="mt-5 flex h-12 w-full items-center justify-center gap-2 rounded-xl border border-slate-200 bg-slate-100 px-6 text-sm font-bold uppercase tracking-wider text-brand-dim">Ranking de ' + top.c.nome.toLowerCase() + ' · Em breve</div>';
    const ctaSegunda = segundo.c.publicada
      ? '<a href="' + segundo.c.url + '" class="font-bold text-orange-700 underline decoration-orange-300 hover:decoration-orange-600">' + segundo.c.nome + '</a>'
      : '<strong class="text-ink">' + segundo.c.nome + '</strong> <span class="rounded-full border border-slate-200 bg-slate-100 px-2 py-0.5 text-[10px] font-bold uppercase tracking-wider text-brand-dim">Em breve</span>';
    out.innerHTML =
      '<p class="text-xs font-extrabold uppercase tracking-[0.16em] text-orange-700">Nossa recomendação para você</p>' +
      '<div class="mt-3 flex items-start gap-4">' +
        '<span class="flex h-14 w-14 shrink-0 items-center justify-center rounded-2xl bg-brand-gradient text-2xl shadow-cta" aria-hidden="true">' + top.c.icone + '</span>' +
        '<div><h3 class="font-display text-2xl font-extrabold text-ink">' + top.c.nome + '</h3>' +
        '<p class="mt-1 text-sm text-brand-muted">' + top.c.porque + '</p></div>' +
      '</div>' +
      ctaPrincipal +
      '<div class="mt-4 rounded-xl border border-slate-200 bg-slate-50 p-4 text-sm text-brand-muted">' +
        '<strong class="text-ink">Segunda opção:</strong> ' + ctaSegunda +
        (segundo.motivos.length ? ' — atenção: ' + segundo.motivos.join(' e ') + '.' : ' — também combina com o seu perfil.') +
      '</div>';
    out.classList.remove('hidden');
    (window.dataLayer = window.dataLayer || []).push({ event: 'planejador_resultado', recomendacao: top.id, segunda_opcao: segundo.id });
  }

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const r = {
      objetivo: valor('objetivo'),
      espaco: Number(valor('espaco')),
      orcamento: Number(valor('orcamento')),
      impacto: valor('impacto')
    };
    if (!r.objetivo || !r.espaco || !r.orcamento || !r.impacto) {
      out.classList.remove('hidden');
      out.innerHTML = '<p class="text-sm font-semibold text-orange-700">Responda as 4 perguntas para ver a recomendação.</p>';
      return;
    }
    render(pontuar(r));
    out.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  });
})();
