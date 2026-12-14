/* Full-screen poster viewer: window.PosterModal.open(url) shows the poster page in an overlay with a close (X) button. */
(function () {
  var overlay = null, frame = null, closeBtn = null, lastFocus = null;
  function build() {
    overlay = document.createElement('div');
    overlay.className = 'poster-modal';
    overlay.setAttribute('role', 'dialog');
    overlay.setAttribute('aria-modal', 'true');
    overlay.setAttribute('aria-label', 'פוסטר');
    frame = document.createElement('iframe');
    frame.className = 'poster-modal__frame';
    frame.title = 'פוסטר';
    closeBtn = document.createElement('button');
    closeBtn.type = 'button';
    closeBtn.className = 'poster-modal__close';
    closeBtn.setAttribute('aria-label', 'סגירה');
    closeBtn.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>';
    closeBtn.addEventListener('click', close);
    overlay.addEventListener('click', function (e) { if (e.target === overlay) close(); });
    overlay.appendChild(frame);
    overlay.appendChild(closeBtn);
    document.body.appendChild(overlay);
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && overlay.classList.contains('is-open')) close(); });
  }
  function open(url) {
    if (!overlay) build();
    lastFocus = document.activeElement;
    frame.src = url;
    overlay.classList.add('is-open');
    document.documentElement.classList.add('poster-modal-lock');
    closeBtn.focus();
  }
  function close() {
    overlay.classList.remove('is-open');
    document.documentElement.classList.remove('poster-modal-lock');
    frame.src = 'about:blank';
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }
  window.PosterModal = { open: open, close: close };
})();
