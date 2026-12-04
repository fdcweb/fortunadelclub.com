/* FortunaDelClub – Shared JS
   Handles: mobile nav, active navigation, tab switching, scroll animations
*/

// ── Mobile nav toggle ───────────────────────────────────────────────────────
function toggleNav(btn) {
  const nav = document.getElementById('main-nav');
  if (!nav) return;
  const open = nav.classList.toggle('open');
  btn.setAttribute('aria-expanded', open);
  btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
}

// ── Tab switching ───────────────────────────────────────────────────────────
function switchTab(btn, targetId) {
  document.querySelectorAll('.tab-btn').forEach(b => {
    b.classList.remove('active');
    b.setAttribute('aria-selected', 'false');
  });
  document.querySelectorAll('.tab-content').forEach(c => {
    c.classList.remove('active');
  });
  btn.classList.add('active');
  btn.setAttribute('aria-selected', 'true');
  const target = document.getElementById(targetId);
  if (target) target.classList.add('active');
}

// ── Scroll fade-in ──────────────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', function () {
  const pathname = location.pathname.replace(/\/+$/, '');
  const page = pathname.split('/').pop() || 'index.html';
  const isKeralaReference = /^\/kerala-(weekly|bumper)\//.test(pathname);
  const activeLink = isKeralaReference
    ? document.querySelector('#main-nav a[href$="kerala-lottery.html"]')
    : document.querySelector(
        page === 'index.html' ? '#main-nav a[href="/"]' : '#main-nav a[href="' + page + '"]'
      );
  if (activeLink) {
    activeLink.classList.add('active');
    activeLink.setAttribute('aria-current', isKeralaReference ? 'location' : 'page');
  }

  const observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) {
        e.target.style.opacity = '1';
        e.target.style.transform = 'translateY(0)';
      }
    });
  }, { threshold: 0.08 });

  document.querySelectorAll('.info-card, .step, details, .update-card')
    .forEach(function (el) {
      el.style.opacity = '0';
      el.style.transform = 'translateY(16px)';
      el.style.transition = 'opacity 0.4s ease, transform 0.4s ease';
      observer.observe(el);
    });
});
