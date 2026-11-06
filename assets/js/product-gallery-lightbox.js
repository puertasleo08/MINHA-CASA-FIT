/**
 * Lightbox da galeria de produto — abre as fotos na própria página.
 * Uso: <div class="product-gallery" data-gallery-images='[{"url":"...","alt":"..."}]'>
 *        <img class="product-gallery-thumb" data-index="0" ...>
 */
(function () {
  const galleries = document.querySelectorAll('.product-gallery[data-gallery-images]');
  if (!galleries.length) return;

  let items = [];
  let index = 0;
  let lastFocus = null;

  const modal = document.createElement('div');
  modal.id = 'product-gallery-lightbox';
  modal.className = 'fixed inset-0 z-[100] hidden items-center justify-center p-4';
  modal.setAttribute('role', 'dialog');
  modal.setAttribute('aria-modal', 'true');
  modal.setAttribute('aria-label', 'Galeria de fotos ampliada');
  modal.innerHTML = `
    <div class="absolute inset-0 bg-slate-950/85 backdrop-blur-sm" data-close></div>
    <button type="button" data-lb="close" class="absolute right-4 top-4 z-10 flex h-11 w-11 items-center justify-center rounded-full border border-white/20 bg-black/50 text-2xl leading-none text-white transition hover:bg-black/70" aria-label="Fechar galeria">&times;</button>
    <button type="button" data-lb="prev" class="absolute left-2 top-1/2 z-10 flex h-11 w-11 -translate-y-1/2 items-center justify-center rounded-full border border-white/20 bg-black/50 text-2xl text-white transition hover:bg-black/70 md:left-6" aria-label="Foto anterior">&#8249;</button>
    <button type="button" data-lb="next" class="absolute right-2 top-1/2 z-10 flex h-11 w-11 -translate-y-1/2 items-center justify-center rounded-full border border-white/20 bg-black/50 text-2xl text-white transition hover:bg-black/70 md:right-6" aria-label="Próxima foto">&#8250;</button>
    <figure class="relative z-[1] flex max-h-[85vh] max-w-[min(100%,960px)] flex-col items-center">
      <img data-lb="image" class="max-h-[78vh] w-auto max-w-full rounded-2xl object-contain shadow-2xl" src="" alt="" referrerpolicy="no-referrer">
      <figcaption data-lb="caption" class="mt-3 max-w-prose text-center text-sm text-slate-200"></figcaption>
      <p data-lb="counter" class="mt-1 text-xs font-semibold text-slate-400"></p>
    </figure>
  `;
  document.body.appendChild(modal);

  const el = (name) => modal.querySelector('[data-lb="' + name + '"]');
  const closeBtn = el('close');
  const prevBtn = el('prev');
  const nextBtn = el('next');
  const imgEl = el('image');
  const captionEl = el('caption');
  const counterEl = el('counter');

  function parseGallery(g) {
    try {
      return JSON.parse(g.getAttribute('data-gallery-images') || '[]');
    } catch {
      return [];
    }
  }

  function show(i) {
    if (!items.length) return;
    index = (i + items.length) % items.length;
    const item = items[index];
    imgEl.src = item.url;
    imgEl.alt = item.alt || '';
    captionEl.textContent = item.alt || '';
    counterEl.textContent = items.length > 1 ? (index + 1) + ' / ' + items.length : '';
    prevBtn.style.display = items.length > 1 ? '' : 'none';
    nextBtn.style.display = items.length > 1 ? '' : 'none';
  }

  function open(startIndex, galleryItems) {
    items = galleryItems;
    if (!items.length) return;
    lastFocus = document.activeElement;
    show(startIndex);
    modal.classList.remove('hidden');
    modal.classList.add('flex');
    document.body.style.overflow = 'hidden';
    closeBtn.focus();
    if (typeof window.gtag === 'function') window.gtag('event', 'abrir_galeria', { produto: document.body.dataset.produto || '' });
  }

  function close() {
    modal.classList.add('hidden');
    modal.classList.remove('flex');
    document.body.style.overflow = '';
    imgEl.src = '';
    if (lastFocus && typeof lastFocus.focus === 'function') lastFocus.focus();
  }

  galleries.forEach((gallery) => {
    const galleryItems = parseGallery(gallery);
    gallery.querySelectorAll('.product-gallery-thumb').forEach((thumb) => {
      thumb.setAttribute('tabindex', '0');
      thumb.setAttribute('role', 'button');
      const go = () => open(Number(thumb.getAttribute('data-index') || 0), galleryItems);
      thumb.addEventListener('click', go);
      thumb.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(); }
      });
    });
  });

  closeBtn.addEventListener('click', close);
  modal.querySelector('[data-close]').addEventListener('click', close);
  prevBtn.addEventListener('click', () => show(index - 1));
  nextBtn.addEventListener('click', () => show(index + 1));

  document.addEventListener('keydown', (e) => {
    if (modal.classList.contains('hidden')) return;
    if (e.key === 'Escape') close();
    if (e.key === 'ArrowLeft') show(index - 1);
    if (e.key === 'ArrowRight') show(index + 1);
  });
})();
