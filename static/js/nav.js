// Top bar: click or tap opens the Products menu and the Plug-ins sub-menu; Escape or a click elsewhere closes them.
// (With a mouse on a wide screen, hovering opens them too: see site.css.)
(function () {
  var nav = document.querySelector('.main-nav');
  var toggle = document.querySelector('.menu-toggle');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }
  function closeAll(except) {
    document.querySelectorAll('.has-menu.open, .has-sub.open').forEach(function (el) {
      if (except && (el === except || el.contains(except))) return;
      el.classList.remove('open');
      var b = el.querySelector(':scope > .nav-btn');
      if (b) b.setAttribute('aria-expanded', 'false');
    });
  }
  document.querySelectorAll('.has-menu > .nav-btn, .has-sub > .nav-btn').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var item = btn.parentElement;
      var open = !item.classList.contains('open');
      closeAll(item);
      item.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
  document.addEventListener('click', function (e) { if (!e.target.closest('.main-nav')) closeAll(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeAll(); });
})();
