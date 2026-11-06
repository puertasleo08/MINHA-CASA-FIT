/**
 * Minha Casa Fit — interações comuns a todas as páginas.
 * Menu mobile, abas, carrosséis, barra fixa de CTA e eventos enviados ao dataLayer do Google Tag Manager.
 */
(function () {
  const $ = (sel, root) => (root || document).querySelector(sel);
  const $$ = (sel, root) => Array.from((root || document).querySelectorAll(sel));
  const track = (name, params) => {
    (window.dataLayer = window.dataLayer || []).push(Object.assign({ event: name }, params));
  };

  const year = $('#y');
  if (year) year.textContent = new Date().getFullYear();

  const toggle = $('#nav-toggle');
  const mobile = $('#mobile-nav');
  if (toggle && mobile) {
    toggle.addEventListener('click', () => {
      const open = mobile.classList.toggle('hidden') === false;
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    $$('a', mobile).forEach((a) => a.addEventListener('click', () => {
      mobile.classList.add('hidden');
      toggle.setAttribute('aria-expanded', 'false');
    }));
  }

  // Abas acessíveis: [data-tabs] > [role=tab][aria-controls] + [role=tabpanel]
  $$('[data-tabs]').forEach((group) => {
    const tabs = $$('[role="tab"]', group);
    const select = (tab, fromUser) => {
      tabs.forEach((t) => {
        const on = t === tab;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        const panel = document.getElementById(t.getAttribute('aria-controls'));
        if (panel) panel.hidden = !on;
      });
      if (fromUser) track('selecionar_aba', { grupo: group.dataset.tabs, aba: tab.dataset.tab || tab.textContent.trim() });
    };
    tabs.forEach((tab, i) => {
      tab.addEventListener('click', () => select(tab, true));
      tab.addEventListener('keydown', (e) => {
        const dir = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (!dir) return;
        e.preventDefault();
        const next = tabs[(i + dir + tabs.length) % tabs.length];
        next.focus();
        select(next, true);
      });
    });
  });

  // Carrosséis: botões [data-slider-prev|next="id-do-trilho"]
  $$('[data-slider-prev], [data-slider-next]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const id = btn.getAttribute('data-slider-prev') || btn.getAttribute('data-slider-next');
      const el = document.getElementById(id);
      if (!el) return;
      const dir = btn.hasAttribute('data-slider-prev') ? -1 : 1;
      el.scrollBy({ left: dir * el.clientWidth * 0.8, behavior: 'smooth' });
    });
  });

  // Cliques de afiliado: <a data-aff="ml|amazon" data-produto="slug" data-posicao="hero|sticky|...">
  document.addEventListener('click', (e) => {
    const a = e.target.closest('a[data-aff]');
    if (!a) return;
    track('clique_afiliado', {
      loja: a.dataset.aff,
      produto: a.dataset.produto || document.body.dataset.produto || '',
      posicao: a.dataset.posicao || '',
      link_url: a.href
    });
  });

  $$('details[data-faq]').forEach((d) => {
    d.addEventListener('toggle', () => {
      if (d.open) track('faq_aberta', { pergunta: ($('summary', d) || d).textContent.trim().slice(0, 100) });
    });
  });

  // Formulário de contato sem backend: <form data-contact-form="email@dominio"> abre o e-mail já preenchido
  const contato = $('[data-contact-form]');
  if (contato) {
    $$('a[data-assunto]').forEach((a) => a.addEventListener('click', () => {
      contato.elements.assunto.value = a.dataset.assunto;
    }));
    contato.addEventListener('submit', (e) => {
      e.preventDefault();
      const f = new FormData(contato);
      const assunto = f.get('assunto') + ' — ' + f.get('nome');
      const corpo = f.get('mensagem') + '\n\n' + (f.get('url') ? 'Página/anúncio: ' + f.get('url') + '\n' : '') + f.get('nome') + ' <' + f.get('email') + '>';
      window.location.href = 'mailto:' + contato.dataset.contactForm + '?subject=' + encodeURIComponent(assunto) + '&body=' + encodeURIComponent(corpo);
      const status = $('[data-contact-status]');
      if (status) status.textContent = 'Se o aplicativo de e-mail não abrir, escreva direto para ' + contato.dataset.contactForm + '.';
      track('contato_enviado', { assunto: f.get('assunto') });
    });
  }

  // Barra fixa aparece depois que o CTA principal sai da tela
  const sticky = $('[data-sticky-bar]');
  const trigger = $('[data-sticky-trigger]');
  if (sticky && trigger && 'IntersectionObserver' in window) {
    const show = (on) => {
      sticky.classList.toggle('translate-y-[120%]', !on);
      sticky.classList.toggle('opacity-0', !on);
      sticky.setAttribute('aria-hidden', on ? 'false' : 'true');
      $$('a, button', sticky).forEach((el) => { el.tabIndex = on ? 0 : -1; });
    };
    show(false);
    new IntersectionObserver(([entry]) => {
      show(!entry.isIntersecting && entry.boundingClientRect.top < 0);
    }).observe(trigger);
  }
})();
