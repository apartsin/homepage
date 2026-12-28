(function () {
  var pubs = Array.isArray(window.RECENT_PUBLICATIONS)
    ? window.RECENT_PUBLICATIONS
    : [];
  var grid = document.getElementById("publications-grid");
  if (!grid || pubs.length === 0) {
    return;
  }

  // Two sections: published journals, then all preprints with the submitted
  // ones first (they keep a status badge); the rest carry no badge.
  var sections = [
    { label: "Published: Since 2025", types: ["Journal"] },
    { label: "Under Review and Reports: Since 2025", types: ["Submitted", "Preprint"] }
  ];

  var grouped = { Journal: [], Submitted: [], Preprint: [] };
  pubs.forEach(function (p, idx) {
    if (grouped[p.type]) {
      grouped[p.type].push({ pub: p, idx: idx });
    }
  });

  // Sort recent first: prefer explicit date (YYYY-MM-DD) when present,
  // then year, then source-file order for ties.
  function dateKey(p) {
    if (p.date) {
      var m = String(p.date).match(/^(\d{4})-(\d{2})(?:-(\d{2}))?/);
      if (m) return (+m[1]) * 10000 + (+m[2]) * 100 + (+(m[3] || 1));
    }
    return (p.year || 0) * 10000;
  }
  function sortByTime(a, b) {
    return dateKey(b.pub) - dateKey(a.pub) || a.idx - b.idx;
  }

  sections.forEach(function (section) {
    // Pool every type this section covers, THEN sort by date across the pool,
    // so a newer Preprint outranks an older Submitted (and vice versa).
    var items = [];
    section.types.forEach(function (t) {
      items = items.concat(grouped[t]);
    });
    items.sort(sortByTime);
    items = items.map(function (x) { return x.pub; });
    if (items.length === 0) {
      return;
    }

    var heading = document.createElement("li");
    heading.className = "pub-section-heading";
    heading.textContent = section.label;
    grid.appendChild(heading);

    items.forEach(function (pub) {
      var li = document.createElement("li");
      li.className = "pub-card";
      li.id = pub.id;

      // The only status badge is "Accepted" (cleared peer review, not yet
      // published). Everything else relies on its section heading.
      var statusText = null, statusMod = null;
      if (pub.accepted) { statusText = "Accepted"; statusMod = "accepted"; }
      if (statusText) {
        var statusEl = document.createElement("span");
        statusEl.className = "pub-card__status pub-card__status--" + statusMod;
        statusEl.textContent = statusText;
        li.appendChild(statusEl);
      }

      var top = document.createElement("div");
      top.className = "pub-card__top";

      var yearSpan = document.createElement("span");
      yearSpan.className = "pub-card__year";
      yearSpan.textContent = pub.year;
      top.appendChild(yearSpan);

      // No type badge on any card; the section heading carries the distinction.


      li.appendChild(top);

      var title = document.createElement("h2");
      title.className = "pub-card__title";
      title.textContent = pub.title;
      li.appendChild(title);

      var meta = document.createElement("p");
      meta.className = "pub-card__meta";
      pub.authors.forEach(function (author, i) {
        if (i > 0) {
          meta.appendChild(document.createTextNode(", "));
        }
        if (author.self) {
          var selfSpan = document.createElement("span");
          selfSpan.className = "pub-card__author-self";
          selfSpan.textContent = author.name;
          meta.appendChild(selfSpan);
        } else {
          meta.appendChild(document.createTextNode(author.name));
        }
      });
      li.appendChild(meta);

      var venue = document.createElement("p");
      venue.className = "pub-card__venue";
      // Drop the trailing publisher tag (MDPI/Nature) from the visible link
      // text; the publisher icon below still keys off the full pub.venue.
      var displayVenue = (pub.venue || "").replace(/\s*\((?:MDPI|Nature)\)\s*$/i, "");
      // Journal cards show only the journal name, not the " · Publisher" suffix.
      if (pub.type === "Journal") {
        displayVenue = displayVenue.replace(/\s*·\s*[^·]*$/, "");
      }
      if (pub.draftHref && pub.venueHref) {
        var repoA = document.createElement("a");
        repoA.href = pub.venueHref;
        repoA.target = "_blank";
        repoA.rel = "noopener noreferrer";
        repoA.textContent = "Project page";
        venue.appendChild(repoA);
        venue.appendChild(document.createTextNode(" · "));
        var draftA = document.createElement("a");
        draftA.href = pub.draftHref;
        draftA.target = "_blank";
        draftA.rel = "noopener noreferrer";
        draftA.textContent = "Draft";
        venue.appendChild(draftA);
      } else if (pub.venueHref) {
        var a = document.createElement("a");
        a.href = pub.venueHref;
        a.target = "_blank";
        a.rel = "noopener noreferrer";
        a.textContent = displayVenue;
        venue.appendChild(a);
      } else {
        venue.textContent = displayVenue;
      }
      li.appendChild(venue);

      if (pub.summary) {
        var summaryP = document.createElement("p");
        summaryP.className = "pub-card__summary";
        summaryP.appendChild(document.createTextNode(pub.summary));
        li.appendChild(summaryP);
      }

      // Publisher icons are shown on preprints/reports (arXiv, GitHub) as a
      // quick visual cue, but hidden on published journal cards where the
      // venue name in the byline already carries the identity.
      var venueLower = (pub.venue || "").toLowerCase();
      var publisher = pub.type === "Journal" ? null : null;
      if (pub.type !== "Journal") {
      if (venueLower.indexOf("nature") !== -1) {
        publisher = { src: "../assets/publishers/springer-nature.svg", alt: "Springer Nature" };
      } else if (venueLower.indexOf("mdpi") !== -1) {
        publisher = { src: "../assets/publishers/mdpi.png", alt: "MDPI" };
      } else if (venueLower.indexOf("ieee access") !== -1 || venueLower.indexOf("ieee") !== -1) {
        publisher = { src: "../assets/publishers/ieee.svg", alt: "IEEE" };
      } else if (venueLower.indexOf("tmlr") !== -1) {
        publisher = { src: "../assets/publishers/tmlr.png", alt: "TMLR" };
      } else if (venueLower.indexOf("arxiv") !== -1) {
        publisher = { src: "../assets/publishers/arxiv.jpg", alt: "arXiv" };
      } else if (venueLower.indexOf("draft") !== -1) {
        publisher = { src: "../assets/publishers/github.svg", alt: "GitHub" };
      }
      }
      if (publisher) {
        li.classList.add("pub-card--with-publisher");
        var badge;
        if (pub.venueHref) {
          badge = document.createElement("a");
          badge.href = pub.venueHref;
          badge.target = "_blank";
          badge.rel = "noopener noreferrer";
        } else {
          badge = document.createElement("span");
        }
        badge.className = "pub-card__publisher";
        badge.setAttribute("aria-label", publisher.alt);
        var img = document.createElement("img");
        img.src = publisher.src;
        img.alt = publisher.alt;
        img.loading = "lazy";
        img.decoding = "async";
        badge.appendChild(img);
        li.appendChild(badge);
      }

      grid.appendChild(li);
    });
  });
})();
