/* Multi-choice filter dropdown.
   MultiFilter.create(selectEl, values, toLabel, onChange) hides a <select> and puts a
   button with a checkbox list after it. The select's first <option> text is the
   "nothing selected" label. An empty selection means "all".
   Used by the course offerings and student projects pages. */
(function () {
  const instances = [];

  function closeAll(except) {
    instances.forEach((m) => { if (m !== except) m.close(); });
  }

  document.addEventListener("click", () => closeAll(null));
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeAll(null); });

  function create(selectEl, values, toLabel, onChange) {
    const label = toLabel || ((v) => v);
    const allLabel = (selectEl.options[0] && selectEl.options[0].textContent) || "All";
    const isHe = /^he/i.test(document.documentElement.lang || "");
    const selected = new Set();

    const wrap = document.createElement("div");
    wrap.className = "multi-filter";
    const button = document.createElement("button");
    button.type = "button";
    button.className = "multi-filter__button";
    button.setAttribute("aria-haspopup", "true");
    button.setAttribute("aria-expanded", "false");
    const panel = document.createElement("div");
    panel.className = "multi-filter__panel";
    panel.hidden = true;

    const boxes = values.map((value) => {
      const row = document.createElement("label");
      row.className = "multi-filter__option";
      const box = document.createElement("input");
      box.type = "checkbox";
      box.value = value;
      box.addEventListener("change", () => {
        if (box.checked) selected.add(value); else selected.delete(value);
        refresh();
        if (onChange) onChange();
      });
      const text = document.createElement("span");
      text.textContent = label(value);
      row.append(box, text);
      panel.appendChild(row);
      return box;
    });

    function refresh() {
      const chosen = values.filter((v) => selected.has(v));
      if (chosen.length === 0) button.textContent = allLabel;
      else if (chosen.length <= 2) button.textContent = chosen.map(label).join(", ");
      else button.textContent = isHe ? `${chosen.length} נבחרו` : `${chosen.length} selected`;
      button.classList.toggle("is-active", chosen.length > 0);
      boxes.forEach((b) => { b.checked = selected.has(b.value); });
    }

    const api = {
      open() { closeAll(api); panel.hidden = false; button.setAttribute("aria-expanded", "true"); },
      close() { panel.hidden = true; button.setAttribute("aria-expanded", "false"); },
      set(list) {
        selected.clear();
        (list || []).forEach((v) => { if (values.includes(v)) selected.add(v); });
        refresh();
      },
      values() { return values.filter((v) => selected.has(v)); },
      matches(cardValues) {
        if (selected.size === 0) return true;
        const list = Array.isArray(cardValues) ? cardValues : [cardValues];
        return list.some((v) => selected.has(v));
      },
    };

    button.addEventListener("click", (e) => {
      e.preventDefault();
      if (panel.hidden) api.open(); else api.close();
    });
    wrap.addEventListener("click", (e) => e.stopPropagation());
    wrap.append(button, panel);
    selectEl.hidden = true;
    selectEl.insertAdjacentElement("afterend", wrap);
    instances.push(api);
    refresh();
    return api;
  }

  /* Read a comma-separated URL parameter as a list. */
  function listParam(params, name, normalize) {
    const norm = normalize || ((v) => v);
    return (params.get(name) || "").split(",").map((v) => norm(v.trim())).filter(Boolean);
  }

  window.MultiFilter = { create, closeAll: () => closeAll(null), listParam };
})();
