(() => {
  const previews = Array.from(document.querySelectorAll('video[data-work-preview]'));
  if (!previews.length || typeof IntersectionObserver !== 'function') return;

  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const visible = new Set();
  const manuallyPaused = new WeakSet();
  const automaticPauses = new WeakSet();
  let selected = null;
  let autoplaying = null;

  function pauseAutomaticPreview() {
    const preview = autoplaying;
    autoplaying = null;
    if (preview && !preview.paused) {
      automaticPauses.add(preview);
      preview.pause();
    }
  }

  function updatePreview() {
    if (document.hidden || reducedMotion.matches || navigator.connection?.saveData) {
      pauseAutomaticPreview();
      selected = null;
      return;
    }

    if (previews.some(preview => preview !== autoplaying && !preview.paused)) {
      pauseAutomaticPreview();
      return;
    }

    if (selected && visible.has(selected)) return;
    pauseAutomaticPreview();
    selected = previews.find(preview => visible.has(preview) && !manuallyPaused.has(preview)) ?? null;
    if (!selected) return;

    const preview = selected;
    autoplaying = preview;
    preview.muted = true;
    preview.play().catch(() => {
      if (autoplaying === preview) autoplaying = null;
    });
  }

  const visibilityThreshold = 0.6;
  const stickyHeaderHeight = document.querySelector('.site-header')?.offsetHeight ?? 0;
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (entry.intersectionRatio >= visibilityThreshold) {
        visible.add(entry.target);
      } else {
        visible.delete(entry.target);
        manuallyPaused.delete(entry.target);
      }
    }
    updatePreview();
  }, {
    threshold: visibilityThreshold,
    rootMargin: `-${stickyHeaderHeight}px 0px 0px 0px`,
  });

  for (const preview of previews) {
    preview.addEventListener('play', () => {
      if (preview !== autoplaying) pauseAutomaticPreview();
    });
    preview.addEventListener('pause', () => {
      if (automaticPauses.delete(preview)) return;
      if (preview === autoplaying) autoplaying = null;
      if (visible.has(preview)) manuallyPaused.add(preview);
    });
    observer.observe(preview);
  }

  document.addEventListener('visibilitychange', updatePreview);
  reducedMotion.addEventListener('change', updatePreview);
})();
