/**
 * Vídeos de compradores em HLS (.m3u8) que só carregam no clique.
 * Safari/iOS tocam HLS nativo; nos demais navegadores o hls.js é baixado uma única vez.
 * Uso: <button type="button" data-hls="https://.../master.m3u8" data-produto="slug" aria-label="..."> (miniatura) </button>
 */
(function () {
  const botoes = document.querySelectorAll('[data-hls]');
  if (!botoes.length) return;

  const HLS_JS = 'https://cdn.jsdelivr.net/npm/hls.js@1.5.20/dist/hls.min.js';
  let carregando = null;

  function carregarHls() {
    if (window.Hls) return Promise.resolve(window.Hls);
    if (!carregando) {
      carregando = new Promise((resolve, reject) => {
        const s = document.createElement('script');
        s.src = HLS_JS;
        s.async = true;
        s.onload = () => resolve(window.Hls);
        s.onerror = reject;
        document.head.appendChild(s);
      });
    }
    return carregando;
  }

  function tocar(botao) {
    const url = botao.dataset.hls;
    const video = document.createElement('video');
    video.className = 'h-full w-full bg-black object-contain';
    video.controls = true;
    video.playsInline = true;
    video.setAttribute('playsinline', '');
    video.setAttribute('aria-label', botao.getAttribute('aria-label') || 'Vídeo de comprador');
    botao.replaceWith(video);

    const falhou = () => {
      const aviso = document.createElement('p');
      aviso.className = 'flex h-full items-center justify-center p-4 text-center text-sm text-slate-300';
      aviso.textContent = 'Não foi possível carregar o vídeo. Ele continua disponível nas opiniões do anúncio.';
      video.replaceWith(aviso);
    };

    if (video.canPlayType('application/vnd.apple.mpegurl')) {
      video.src = url;
      video.addEventListener('error', falhou, { once: true });
      video.play().catch(() => {});
    } else {
      carregarHls().then((Hls) => {
        if (!Hls || !Hls.isSupported()) return falhou();
        const hls = new Hls();
        hls.on(Hls.Events.ERROR, (_e, data) => { if (data.fatal) { hls.destroy(); falhou(); } });
        hls.loadSource(url);
        hls.attachMedia(video);
        video.play().catch(() => {});
      }).catch(falhou);
    }

    (window.dataLayer = window.dataLayer || []).push({ event: 'video_comprador', produto: botao.dataset.produto || '' });
  }

  botoes.forEach((b) => b.addEventListener('click', () => tocar(b), { once: true }));
})();
