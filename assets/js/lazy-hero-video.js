/**
 * Carrega o vídeo do hero só quando ele entra na tela (Intersection Observer).
 * Autoplay sem som; botão opcional para ativar o áudio.
 * Uso: <div class="hero-video-wrap"><video class="lazy-hero-video" data-src="..." muted loop playsinline preload="none"></video></div>
 */
(function () {
  const ICON_MUTED =
    '<svg class="icon-muted h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M11 5L6 9H2v6h4l5 4V5z"/><line x1="23" y1="9" x2="17" y2="15"/><line x1="17" y1="9" x2="23" y2="15"/></svg>';
  const ICON_UNMUTED =
    '<svg class="icon-unmuted hidden h-5 w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M11 5L6 9H2v6h4l5 4V5z"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/></svg>';

  const videos = document.querySelectorAll('video.lazy-hero-video[data-src]');
  if (!videos.length) return;

  function ensureUnmuteButton(wrap, video) {
    if (wrap.querySelector('.hero-video-unmute')) return;
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className =
      'hero-video-unmute absolute bottom-3 right-3 z-10 flex h-10 w-10 items-center justify-center rounded-full bg-black/60 text-white backdrop-blur-sm transition hover:bg-black/80 focus:outline-none focus:ring-2 focus:ring-orange-400';
    btn.setAttribute('aria-label', 'Ativar som do vídeo');
    btn.setAttribute('aria-pressed', 'false');
    btn.innerHTML = ICON_MUTED + ICON_UNMUTED;
    btn.addEventListener('click', () => {
      video.muted = !video.muted;
      const muted = video.muted;
      btn.setAttribute('aria-pressed', muted ? 'false' : 'true');
      btn.setAttribute('aria-label', muted ? 'Ativar som do vídeo' : 'Silenciar vídeo');
      btn.querySelector('.icon-muted').classList.toggle('hidden', !muted);
      btn.querySelector('.icon-unmuted').classList.toggle('hidden', muted);
      if (!muted) video.play().catch(() => {});
    });
    wrap.appendChild(btn);
  }

  function hide(video) {
    video.classList.add('opacity-0');
    video.style.pointerEvents = 'none';
  }

  function load(video) {
    if (video.dataset.loaded === 'true') return;
    video.dataset.loaded = 'true';
    video.addEventListener('error', () => hide(video));
    video.addEventListener('playing', () => {
      video.classList.remove('opacity-0');
      video.style.pointerEvents = '';
    });
    video.src = video.dataset.src;
    video.load();
  }

  function play(video) {
    load(video);
    video.play().catch(() => {});
  }

  videos.forEach((video) => {
    const wrap = video.closest('.hero-video-wrap');
    if (wrap) ensureUnmuteButton(wrap, video);
    hide(video);
  });

  if (!('IntersectionObserver' in window)) {
    videos.forEach(play);
    return;
  }

  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) play(entry.target);
      else if (entry.target.dataset.loaded === 'true') entry.target.pause();
    });
  }, { rootMargin: '80px 0px', threshold: 0.2 });

  videos.forEach((v) => observer.observe(v));
})();
