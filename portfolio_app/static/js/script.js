document.addEventListener('DOMContentLoaded', function () {
  // Footer year
  var yearEl = document.getElementById('year');
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  // Mobile nav toggle
  var toggle = document.getElementById('navToggle');
  var routes = document.querySelector('.routes');
  if (toggle && routes) {
    toggle.addEventListener('click', function () {
      routes.classList.toggle('is-open');
    });
    routes.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () {
        routes.classList.remove('is-open');
      });
    });
  }

  // Terminal typewriter effect
  var output = document.getElementById('jsonOutput');
  if (!output) return;

  var nameEl = document.querySelector('.brand');
  var roleText = document.body.dataset.role || '';

  var payload = window.PROFILE_JSON || null;
  if (!payload) return;

  var text = JSON.stringify(payload, null, 2);
  var i = 0;
  var speed = 12; // ms per character

  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  if (reduceMotion) {
    output.textContent = text;
    return;
  }

  function type() {
    if (i < text.length) {
      output.textContent += text.charAt(i);
      i++;
      setTimeout(type, speed);
    }
  }
  type();
});
