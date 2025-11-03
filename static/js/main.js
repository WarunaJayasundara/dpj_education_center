document.addEventListener('DOMContentLoaded', () => {
  const root = document.documentElement;
  const nav = document.querySelector('.main-nav');

  function setNavHeightVar() {
    if (!nav) return;
    const h = nav.offsetHeight || 86;
    root.style.setProperty('--nav-h', h + 'px');
  }

  // Set initially and on resize (debounced)
  setNavHeightVar();
  let rAF;
  window.addEventListener('resize', () => {
    cancelAnimationFrame(rAF);
    rAF = requestAnimationFrame(setNavHeightVar);
  });

  // Shrink on scroll
  function onScroll() {
    if (!nav) return;
    if (window.scrollY > 6) {
      nav.classList.add('navbar-scrolled');
    } else {
      nav.classList.remove('navbar-scrolled');
    }
  }
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });
});
