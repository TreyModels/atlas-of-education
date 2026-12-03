'use strict';

/* Small shared helpers for animation: reduced-motion check, easing, tweens, and an
   "is it on screen" observer so canvases pause when scrolled away. Vanilla, no dependencies. */
(function () {
  const mq = window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)') : null;
  const reduced = () => !!(mq && mq.matches);
  const easeOut = (t) => 1 - Math.pow(1 - t, 3);
  const easeInOut = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);

  /* tween(ms, onFrame(eased, raw), onDone) -> cancel(). Jumps straight to the end when motion is reduced. */
  function tween(ms, onFrame, onDone, ease = easeOut) {
    if (reduced() || ms <= 0) {
      onFrame(1, 1);
      if (onDone) onDone();
      return () => {};
    }
    let id = 0;
    let start = 0;
    let stopped = false;
    const step = (ts) => {
      if (stopped) return;
      if (!start) start = ts;
      const raw = Math.min(1, (ts - start) / ms);
      onFrame(ease(raw), raw);
      if (raw < 1) id = requestAnimationFrame(step);
      else if (onDone) onDone();
    };
    id = requestAnimationFrame(step);
    return () => { stopped = true; cancelAnimationFrame(id); };
  }

  /* watchVisible(el, cb(visible)) calls back when the element enters or leaves the viewport. */
  function watchVisible(el, cb) {
    if (!('IntersectionObserver' in window)) { cb(true); return () => {}; }
    const io = new IntersectionObserver((entries) => {
      for (const e of entries) cb(e.isIntersecting);
    }, { rootMargin: '80px' });
    io.observe(el);
    return () => io.disconnect();
  }

  /* Most phones: fewer animated dots. */
  const isSmall = () => Math.min(window.innerWidth, screen.width || 9999) < 640;

  window.GZ_MOTION = { reduced, easeOut, easeInOut, tween, watchVisible, isSmall, mq };
})();
