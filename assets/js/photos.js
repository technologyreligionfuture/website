(function () {
  var links = Array.prototype.slice.call(document.querySelectorAll('#gallery a'));
  var box = document.getElementById('lightbox');
  var img = box.querySelector('.lb-img');
  var count = box.querySelector('.lb-count');
  var current = 0, opener = null;

  function show(i) {
    current = (i + links.length) % links.length;
    img.src = links[current].getAttribute('href');
    img.alt = links[current].querySelector('img').alt;
    count.textContent = (current + 1) + ' / ' + links.length;
    var next = links[(current + 1) % links.length].getAttribute('href');
    new Image().src = next;
  }
  function open(i) { opener = links[i]; box.hidden = false; document.body.style.overflow = 'hidden'; show(i); box.querySelector('.lb-close').focus(); }
  function close() { box.hidden = true; document.body.style.overflow = ''; img.removeAttribute('src'); if (opener) opener.focus(); }

  links.forEach(function (a, i) { a.addEventListener('click', function (e) { e.preventDefault(); open(i); }); });
  box.querySelector('.lb-close').addEventListener('click', close);
  box.querySelector('.lb-prev').addEventListener('click', function () { show(current - 1); });
  box.querySelector('.lb-next').addEventListener('click', function () { show(current + 1); });
  box.addEventListener('click', function (e) { if (e.target === box) close(); });
  document.addEventListener('keydown', function (e) {
    if (box.hidden) return;
    if (e.key === 'Escape') close();
    else if (e.key === 'ArrowLeft') show(current - 1);
    else if (e.key === 'ArrowRight') show(current + 1);
  });
  var x0 = null;
  box.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  box.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 50) show(current + (dx < 0 ? 1 : -1));
  });
})();
