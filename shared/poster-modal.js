/* Full-screen poster viewer: window.PosterModal.open(url) shows the poster page in an overlay with a close (X) button.
   The browser Back button closes the viewer (a history entry is added on open). */
(function () {
  var overlay = null, frame = null, closeBtn = null, lastFocus = null, pushed = false;
  function build() {
    overlay = document.createElement('div');
    overlay.className = 'poster-modal';
    overlay.setAttribute('role', 'dialog');
    overlay.setAttribute('aria-modal', 'true');
    overlay.setAttribute('aria-label', 'פוסטר');
    closeBtn = document.createElement('button');
    closeBtn.type = 'button';
    closeBtn.className = 'poster-modal__close';
    closeBtn.setAttribute('aria-label', 'סגירה');
    closeBtn.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>';
    closeBtn.addEventListener('click', close);
    overlay.addEventListener('click', function (e) { if (e.target === overlay) close(); });
    overlay.appendChild(closeBtn);
    document.body.appendChild(overlay);
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && isOpen()) close(); });
    window.addEventListener('popstate', function () { if (isOpen()) { pushed = false; hide(); } });
    window.addEventListener('pageshow', function (e) { if (e.persisted && isOpen()) { pushed = false; hide(); } });
  }
  function isOpen() { return overlay && overlay.classList.contains('is-open'); }
  function open(url) {
    if (!overlay) build();
    lastFocus = document.activeElement;
    // A fresh iframe per open: its first load adds no history entry, so Back never navigates inside it.
    if (frame) frame.remove();
    frame = document.createElement('iframe');
    frame.className = 'poster-modal__frame';
    frame.title = 'פוסטר';
    frame.src = url;
    overlay.insertBefore(frame, closeBtn);
    overlay.classList.add('is-open');
    document.documentElement.classList.add('poster-modal-lock');
    try { history.pushState({ posterModal: 1 }, ''); pushed = true; } catch (e) { pushed = false; }
    closeBtn.focus();
  }
  function hide() {
    overlay.classList.remove('is-open');
    document.documentElement.classList.remove('poster-modal-lock');
    if (frame) { frame.remove(); frame = null; }
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }
  function close() {
    if (!isOpen()) return;
    if (pushed) { pushed = false; history.back(); } else { hide(); }
  }
  window.PosterModal = { open: open, close: close };
})();
