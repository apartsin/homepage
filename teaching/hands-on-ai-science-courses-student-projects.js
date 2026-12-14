(function () {
  const sourceProjects = Array.isArray(window.STUDENT_PROJECTS)
    ? window.STUDENT_PROJECTS
    : (typeof STUDENT_PROJECTS !== 'undefined' && Array.isArray(STUDENT_PROJECTS) ? STUDENT_PROJECTS : null);

  if (!Array.isArray(sourceProjects)) {
    return;
  }

  /* Hebrew twin page: <html lang="he"> switches visible labels to Hebrew.
     Filter values and URL parameters stay in English so links work on both pages. */
  const IS_HE = /^he/i.test(document.documentElement.lang || '');
  const HE_PROJECTS = window.STUDENT_PROJECTS_HE || {};
  const HE_NAMES = window.STUDENT_NAMES_HE || {};
  const HE_LABELS = {
    'Holon Institute of Technology': 'מכון טכנולוגי חולון',
    'Bar-Ilan University': 'אוניברסיטת בר-אילן',
    'Tel Aviv University': 'אוניברסיטת תל אביב',
    'The Academic College of Tel Aviv-Yafo': 'המכללה האקדמית תל אביב-יפו',
    'Images and Vision': 'תמונות וראייה',
    'Workshop in Computer Vision': 'סדנה בראייה ממוחשבת',
    'Workshop in Generative Vision Models': 'סדנה במודלי ראייה גנרטיביים',
    'Deep Generative Models': 'מודלים גנרטיביים עמוקים',
    'LLMs in Healthcare': 'מודלי שפה גדולים ברפואה',
    'Workshop in Applied LLM Systems': 'סדנה במערכות LLM יישומיות',
    'LLMs and Agents': 'מודלי שפה גדולים וסוכנים',
    'Fall': 'סתיו', 'Spring': 'אביב', 'Fall-Spring': 'סתיו-אביב',
    'Not specified': 'לא צוין',
    'Paper': 'מאמר', 'Open': 'פתיחה',
  };
  const tr = (text) => (IS_HE && HE_LABELS[text]) || text;
  const trTerm = (term) => {
    if (!IS_HE) return term;
    const m = String(term || '').match(/^(\d{4})\s+(.+)$/);
    return m ? `${tr(m[2])} ${m[1]}` : tr(term);
  };
  const trNames = (names) => (IS_HE
    ? String(names || '').split(/\s*,\s*/).map((n) => HE_NAMES[n] || n).join(', ')
    : names);

  function normalizeAuthors(value) {
    return String(value || '')
      .replace(/[;|]/g, ',')
      .replace(/\s+and\s+/gi, ', ')
      .replace(/\s*&\s*/g, ', ')
      .replace(/\s*,\s*/g, ', ')
      .replace(/\s+/g, ' ')
      .replace(/^,\s*|\s*,$/g, '')
      .trim();
  }

  function normalizeProject(project) {
    if (!project || typeof project !== 'object') {
      return null;
    }

    const title = project.t || project.title || '';
    const course = project.c || project.course || '';
    if (!title || !course) {
      return null;
    }

    const links = Array.isArray(project.l)
      ? project.l
      : (Array.isArray(project.links) ? project.links : []);

    let normalizedTitle = String(title).trim();
    if (/^RegUl AI tion$/i.test(normalizedTitle)) {
      normalizedTitle = 'RegulAItion';
    }

    return {
      t: normalizedTitle,
      c: String(course).trim(),
      a: normalizeAuthors(project.a || project.authors || ''),
      d: String(project.d || project.description || '').trim(),
      i: String(project.i || project.image || '').trim(),
      p: String(project.p || project.partner || '').trim(),
      l: links.map((link) => ({
        k: String(link && (link.k || link.label) ? (link.k || link.label) : '').trim(),
        u: String(link && (link.u || link.href) ? (link.u || link.href) : '').trim(),
      })).filter((link) => link.u),
    };
  }

  const projects = sourceProjects
    .map(normalizeProject)
    .filter((project) => project && project.t && project.c)
    .filter((project) => !/^LLM EvalSphere$/i.test(project.t));
  const grid = document.getElementById('student-projects-grid');
  const typeSelect = document.getElementById('student-project-filter-type');
  const institutionSelect = document.getElementById('student-project-filter-institution');
  const resetBtn = document.getElementById('student-project-filter-reset');
  const status = document.getElementById('student-project-status');

  if (!grid || !typeSelect || !institutionSelect || !resetBtn || !status) {
    return;
  }

  function titleCase(text) {
    return String(text || '')
      .split(/\s+/)
      .filter(Boolean)
      .map((chunk) => chunk.charAt(0).toUpperCase() + chunk.slice(1).toLowerCase())
      .join(' ');
  }

  function parseInstitutionToken(token) {
    const value = String(token || '').trim().toUpperCase();
    const map = {
      HIT: 'Holon Institute of Technology',
      BIU: 'Bar-Ilan University',
      TAU: 'Tel Aviv University',
      MTA: 'The Academic College of Tel Aviv-Yafo',
    };
    return map[value] || titleCase(token);
  }

  const institutionLogos = {
    'Holon Institute of Technology': '../assets/teaching/other-cs-courses/logos/hit.png',
    'Bar-Ilan University': '../assets/teaching/other-cs-courses/logos/biu.png',
    'Tel Aviv University': '../assets/teaching/other-cs-courses/logos/tau.png',
    'The Academic College of Tel Aviv-Yafo': '../assets/teaching/other-cs-courses/logos/mta.jpg',
  };

  function institutionAbbrev(name) {
    const map = {
      'Holon Institute of Technology': 'HIT',
      'Bar-Ilan University': 'BIU',
      'Tel Aviv University': 'TAU',
      'The Academic College of Tel Aviv-Yafo': 'MTA',
    };
    return map[name] || String(name || 'UNI').slice(0, 3).toUpperCase();
  }

  function parseDateToken(token) {
    const value = String(token || '').trim();
    const termMatch = value.match(/^(\d{4})([FS])$/i);
    if (termMatch) {
      const year = termMatch[1];
      const term = termMatch[2].toUpperCase() === 'F' ? 'Fall' : 'Spring';
      return `${year} ${term}`;
    }
    const rangeMatch = value.match(/^(\d{4})\/(\d{2})$/);
    if (rangeMatch) {
      return `${rangeMatch[1]}/${rangeMatch[2]}`;
    }
    const yearMatch = value.match(/^(\d{4})$/);
    if (yearMatch) {
      return yearMatch[1];
    }
    return value || 'Not specified';
  }

  function parseSemesterToken(token, dateText) {
    const rawToken = String(token || '').trim();
    if (/^\d{4}[Ff]$/.test(rawToken) || /\bFall\b/i.test(dateText)) {
      return 'Fall';
    }
    if (/^\d{4}[Ss]$/.test(rawToken) || /\bSpring\b/i.test(dateText)) {
      return 'Spring';
    }
    if (/^\d{4}\/\d{2}$/.test(rawToken)) {
      return 'Fall-Spring';
    }
    return 'Not specified';
  }

  function yearFromDate(dateText) {
    const match = String(dateText || '').match(/\b(19|20)\d{2}\b/);
    return match ? match[0] : 'Not specified';
  }

  function inferType(instanceTitle) {
    const value = String(instanceTitle || '').toLowerCase();
    if (/vision|image|generative models|computer vision|genai/.test(value)) {
      return 'Vision AI';
    }
    if (/llm|language|agent|convers/.test(value)) {
      return 'Language AI';
    }
    if (/scalable|big data|distributed|cloud|data science/.test(value)) {
      return 'Scalable AI';
    }
    return 'AI Systems';
  }

  function typeSlugFromLabel(label) {
    const normalized = String(label || '').trim().toLowerCase();
    if (normalized === 'conversation ai' || normalized === 'language ai') return 'language-ai';
    if (normalized === 'vision ai') return 'vision-ai';
    if (normalized === 'scalable ai') return 'scalable-ai';
    return 'ai-systems';
  }

  function typeLabelFromSlug(slug) {
    const normalized = String(slug || '').trim().toLowerCase();
    if (normalized === 'language-ai' || normalized === 'conversation-ai') return 'Language AI';
    if (normalized === 'vision-ai') return 'Vision AI';
    if (normalized === 'scalable-ai') return 'Scalable AI';
    if (normalized === 'ai-systems') return 'AI Systems';
    return '';
  }

  function normalizeCourseInstanceName(value) {
    const text = String(value || '').replace(/\s+/g, ' ').trim();
    const canonical = {
      'LLMs & Agents': 'LLMs and Agents',
      'Workshop: LLM Applications': 'Workshop in Applied LLM Systems',
      'Workshop: GenAI Applications': 'Workshop in Generative Vision Models',
      'Workshop: Computer Vision': 'Workshop in Computer Vision',
    };
    return canonical[text] || text.replace(/\s*&\s*/g, ' and ');
  }

  function parseCourseMeta(courseLabel) {
    const raw = String(courseLabel || '').trim();
    const [instancePartRaw, rightPartRaw] = raw.split(/\s-\s(.+)/);
    const instancePart = normalizeCourseInstanceName(String(instancePartRaw || raw).trim());
    const rightPart = String(rightPartRaw || '').trim();
    let institution = 'Not specified';
    let courseInstance = rightPart || raw;
    let date = 'Not specified';

    if (rightPart) {
      const tokens = rightPart.split(/\s+/).filter(Boolean);
      const dateToken = tokens.length > 0 ? tokens[tokens.length - 1] : '';
      date = parseDateToken(dateToken);
      if (tokens.length >= 1) {
        institution = parseInstitutionToken(tokens[0]);
      }
      var semester = parseSemesterToken(dateToken, date);
    }

    if (typeof semester === 'undefined') {
      semester = parseSemesterToken('', date);
    }

    const type = inferType(instancePart);
    return {
      instanceTitle: instancePart,
      institution,
      courseInstance,
      date,
      year: yearFromDate(date),
      semester,
      type,
      typeSlug: typeSlugFromLabel(type),
    };
  }

  function normalizeDescription(rawDescription, authors) {
    let text = String(rawDescription || '').replace(/\s+/g, ' ').trim();
    if (!text) {
      return '';
    }

    text = text.replace(/\.{3,}\s*$/g, '').trim();

    const authorText = String(authors || '').replace(/\s+/g, ' ').trim();
    if (authorText && text.toLowerCase().startsWith(authorText.toLowerCase())) {
      text = text.slice(authorText.length).trim();
    }

    text = text.replace(/^[A-Z][a-z]+(?:\s+[A-Z][a-z]+){0,5}\s+(?=(?:A|An|The|This|It)\s)/, '').trim();

    const sentenceSplit = text.split(/(?<=[.!?])\s+/).filter(Boolean);
    if (sentenceSplit.length > 1) {
      const first = sentenceSplit[0].trim();
      const second = sentenceSplit[1].trim();
      if (first.length < 110) {
        text = `${first} ${second}`;
      } else {
        text = first;
      }
    }

    if (text.length > 210) {
      const cutIndex = text.lastIndexOf(' ', 206);
      text = `${text.slice(0, cutIndex > 80 ? cutIndex : 206).trim()}.`;
    }

    return text;
  }

  function optionLabelFromSlug(slug) {
    return typeLabelFromSlug(slug) || String(slug || '');
  }

  function appendOptions(selectEl, values, toLabel) {
    values.forEach((value) => {
      const option = document.createElement('option');
      option.value = value;
      option.textContent = toLabel(value);
      selectEl.appendChild(option);
    });
  }

  const usedIds = new Set();
  const slugify = (s) => String(s || '')
    .toLowerCase()
    .normalize('NFKD').replace(/[̀-ͯ]/g, '')
    .replace(/&/g, ' and ')
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')
    .slice(0, 80);


  // ---- Poster icon with hover preview ----
  const POSTER_SET = new Set(window.STUDENT_POSTERS || []);
  const POSTER_ALIAS = { RegulAItion: 'regul-ai-tion' };
  const posterSlug = (t) => POSTER_ALIAS[t] || String(t || '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  const POSTER_W = 460, POSTER_H = 800;
  let posterPop = null, posterHideTimer = null;
  function getPosterPop() {
    if (posterPop) return posterPop;
    posterPop = document.createElement('div');
    posterPop.className = 'sp-poster-pop';
    posterPop.setAttribute('aria-hidden', 'true');
    const frame = document.createElement('iframe');
    frame.title = IS_HE ? 'פוסטר הפרויקט' : 'Project poster';
    frame.setAttribute('tabindex', '-1');
    frame.width = POSTER_W; frame.height = POSTER_H;
    posterPop.appendChild(frame);
    posterPop.addEventListener('mouseenter', () => clearTimeout(posterHideTimer));
    posterPop.addEventListener('mouseleave', hidePoster);
    document.body.appendChild(posterPop);
    return posterPop;
  }
  function showPoster(icon) {
    clearTimeout(posterHideTimer);
    const pop = getPosterPop();
    const frame = pop.firstChild;
    if (frame.getAttribute('src') !== icon.href) frame.setAttribute('src', icon.href);
    const scale = Math.min(0.62, (window.innerHeight - 24) / POSTER_H, (window.innerWidth - 24) / POSTER_W);
    const w = Math.round(POSTER_W * scale), h = Math.round(POSTER_H * scale);
    frame.style.transform = 'scale(' + scale + ')';
    pop.style.width = w + 'px'; pop.style.height = h + 'px';
    const r = icon.getBoundingClientRect();
    let left = r.right + 10;
    if (left + w > window.innerWidth - 12) left = r.left - w - 10;
    left = Math.max(12, Math.min(left, window.innerWidth - w - 12));
    let top = Math.max(12, Math.min(r.top - 20, window.innerHeight - h - 12));
    pop.style.left = left + 'px'; pop.style.top = top + 'px';
    pop.classList.add('is-open');
  }
  function hidePoster() {
    clearTimeout(posterHideTimer);
    posterHideTimer = setTimeout(() => { if (posterPop) posterPop.classList.remove('is-open'); }, 120);
  }
  function addPosterIcon(article, title, displayTitle) {
    const slug = posterSlug(title);
    if (!POSTER_SET.has(slug)) return;
    const a = document.createElement('a');
    a.className = 'sp-poster-icon';
    a.href = 'posters/' + slug + '.html';
    a.target = '_blank';
    a.rel = 'noopener';
    const label = IS_HE ? 'פוסטר הפרויקט' : 'Project poster';
    a.setAttribute('aria-label', label + ': ' + displayTitle);
    a.title = label;
    a.innerHTML = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><rect x="5" y="2.5" width="14" height="19" rx="2.2" fill="none" stroke="currentColor" stroke-width="1.8"/><rect x="7.6" y="5.2" width="8.8" height="5.6" rx="1" fill="currentColor"/><path d="M7.8 13.6h8.4M7.8 16.4h5.6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>';
    if (window.matchMedia('(hover: hover)').matches) {
      a.addEventListener('mouseenter', () => showPoster(a));
      a.addEventListener('mouseleave', hidePoster);
      a.addEventListener('focus', () => showPoster(a));
      a.addEventListener('blur', hidePoster);
    }
    const media = article.querySelector('.content-card__media');
    if (media) media.appendChild(a); else article.prepend(a);
  }

  const cards = projects.map((project) => {
    const courseMeta = parseCourseMeta(project.c);
    const heEntry = IS_HE ? HE_PROJECTS[project.t] : null;
    const displayTitle = (heEntry && heEntry[0]) || project.t;
    const article = document.createElement('article');
    article.className = 'content-card content-card--collection student-project-card';
    // Stable, human-readable id for deep-linking (#project-my-title).
    let baseId = 'project-' + (slugify(project.t) || 'card');
    let uniqueId = baseId, n = 2;
    while (usedIds.has(uniqueId)) { uniqueId = baseId + '-' + n; n += 1; }
    usedIds.add(uniqueId);
    article.id = uniqueId;
    article.dataset.type = courseMeta.typeSlug;
    article.dataset.institution = courseMeta.institution;
    article.dataset.year = courseMeta.year;
    article.dataset.semester = courseMeta.semester;
    var termVal = (courseMeta.year || "") + (courseMeta.semester && courseMeta.semester !== "Not specified" ? " " + courseMeta.semester : "");
    article.dataset.term = termVal.trim() || "Not specified";
    article.dataset.courseTitle = courseMeta.instanceTitle || "";

    if (project.i) {
      const media = document.createElement('div');
      media.className = 'content-card__media';
      const img = document.createElement('img');
      img.src = project.i;
      img.alt = displayTitle;
      img.loading = 'lazy';
      img.decoding = 'async';
      media.appendChild(img);
      article.appendChild(media);
    }
    addPosterIcon(article, project.t, displayTitle);

    const body = document.createElement('div');
    body.className = 'content-card__body';

    const topRow = document.createElement('div');
    topRow.className = 'student-project-card__top';

    const yearTag = document.createElement('span');
    yearTag.className = 'student-project-card__chip student-project-card__chip--year';
    yearTag.textContent = courseMeta.year;
    topRow.appendChild(yearTag);

    const institutionTag = document.createElement('span');
    institutionTag.className = 'student-project-card__institution';
    institutionTag.setAttribute('aria-label', courseMeta.institution);
    institutionTag.title = courseMeta.institution;
    const logo = institutionLogos[courseMeta.institution];
    if (logo) {
      const logoImg = document.createElement('img');
      logoImg.src = logo;
      logoImg.alt = IS_HE ? `לוגו ${tr(courseMeta.institution)}` : `${courseMeta.institution} logo`;
      logoImg.loading = 'lazy';
      logoImg.decoding = 'async';
      institutionTag.appendChild(logoImg);
    } else {
      institutionTag.textContent = institutionAbbrev(courseMeta.institution);
    }
    topRow.appendChild(institutionTag);

    var syllabusHrefs = {
      'language-ai': '../courses/hos/series/language-ai.html',
      'vision-ai': '../courses/hos/series/vision-ai.html',
      'scalable-ai': '../courses/hos/series/scalable-ai.html'
    };
    var syllabusHref = syllabusHrefs[courseMeta.typeSlug];

    const typeTag = syllabusHref ? document.createElement('a') : document.createElement('span');
    typeTag.className = 'student-project-card__chip student-project-card__chip--type';
    typeTag.textContent = courseMeta.type;
    if (syllabusHref) {
      typeTag.href = syllabusHref;
      typeTag.title = IS_HE ? 'סילבוס ' + courseMeta.type : 'Open ' + courseMeta.type + ' syllabus';
      typeTag.style.textDecoration = 'none';
    }
    topRow.appendChild(typeTag);

    var courseIcons = {
      'language-ai': '../assets/courses/hos-series/llm-course/img-006-language-ai-gemini.png',
      'vision-ai': '../assets/courses/hos-series/embvision-course/img-008-vision-ai-gemini.png',
      'scalable-ai': '../assets/courses/hos-series/bigdata-course/img-012-scalable-ai-gemini.png'
    };
    var courseIconSrc = courseIcons[courseMeta.typeSlug];
    if (courseIconSrc) {
      var cIcon = document.createElement('img');
      cIcon.src = courseIconSrc;
      cIcon.alt = (courseMeta.type || '') + ' course';
      cIcon.loading = 'lazy';
      cIcon.style.cssText = 'width:22px;height:22px;object-fit:cover;border-radius:4px;border:1px solid var(--site-border,rgba(24,32,42,0.14));';
      if (syllabusHref) {
        var cIconLink = document.createElement('a');
        cIconLink.href = syllabusHref;
        cIconLink.title = 'Open ' + courseMeta.type + ' syllabus';
        cIconLink.style.cssText = 'display:inline-flex;line-height:0;';
        cIconLink.appendChild(cIcon);
        topRow.appendChild(cIconLink);
      } else {
        topRow.appendChild(cIcon);
      }
    }

    body.appendChild(topRow);

    /* Title */
    const title = document.createElement('h2');
    title.className = 'content-card__title';
    title.textContent = displayTitle;
    if (heEntry && /^[\x00-\x7F]+$/.test(displayTitle)) title.dir = 'ltr';
    body.appendChild(title);

    /* Course name */
    const courseTag = document.createElement('p');
    courseTag.className = 'student-project-card__course-name';
    courseTag.textContent = tr(courseMeta.instanceTitle || courseMeta.courseInstance);
    body.appendChild(courseTag);

    /* Description (no label, flows naturally) */
    const shortDescription = (heEntry && heEntry[1]) || normalizeDescription(project.d, project.a);
    if (shortDescription) {
      const desc = document.createElement('p');
      desc.className = 'content-card__desc student-project-card__desc';
      desc.textContent = shortDescription;
      body.appendChild(desc);
    }

    /* Partner badge (sits just above the divider that separates the students list) */
    if (project.p) {
      const partnerWrap = document.createElement('div');
      partnerWrap.className = 'student-project-card__partner-wrap';
      partnerWrap.style.cssText = 'margin: -2px 0 -2px; display: flex; justify-content: flex-end;';
      const partner = document.createElement('img');
      partner.src = project.p;
      partner.alt = IS_HE ? 'לוגו שותף' : 'Partner logo';
      partner.loading = 'lazy';
      partner.decoding = 'async';
      partner.className = 'student-project-card__partner';
      partner.style.cssText = 'height:32px;width:auto;max-width:140px;object-fit:contain;display:block;';
      partnerWrap.appendChild(partner);
      body.appendChild(partnerWrap);
    }

    /* Students (inline, no label) */
    if (project.a) {
      const meta = document.createElement('p');
      meta.className = 'content-card__meta student-project-card__students';
      meta.textContent = trNames(project.a);
      body.appendChild(meta);
    }

    const links = (project.l || [])
      .filter((link) => link && link.u)
      .filter((link) => !/^course page$/i.test(String(link.k || '').trim()));

    const bottomRow = document.createElement('div');
    bottomRow.className = 'student-project-card__bottom';

    if (links.length > 0) {
      const linksWrap = document.createElement('div');
      linksWrap.className = 'content-card__links student-project-card__links';
      const rankLink = (link) => {
        const key = String(link.k || '').toLowerCase();
        const href = String(link.u || '').toLowerCase();
        if (key.includes('github') || href.includes('github.com')) return 0;
        if (key === 'paper') return 1;
        return 2;
      };
      const orderedLinks = links.slice().sort((a, b) => rankLink(a) - rankLink(b));
      const hasGithub = orderedLinks.some((link) => /github/i.test(link.k || '') || /github\.com/i.test(link.u || ''));
      const hasPaper = orderedLinks.some((link) => /^paper$/i.test(link.k || ''));
      if (hasGithub && hasPaper) {
        linksWrap.classList.add('content-card__links--dual', 'student-project-card__links--paired');
      }
      orderedLinks.forEach((link) => {
        const anchor = document.createElement('a');
        anchor.className = 'content-card__link';
        anchor.href = link.u;
        const isGithub = /github/i.test(link.k || '') || /github\.com/i.test(link.u || '');
        const label = isGithub ? 'GitHub' : tr(link.k || 'Open');
        if (isGithub) {
          anchor.classList.add('content-card__link--github');
          anchor.innerHTML = '<span class="student-link-icon" aria-hidden="true"></span><span>GitHub</span>';
        } else {
          anchor.textContent = label;
        }
        if (/^https?:\/\//i.test(link.u)) {
          anchor.target = '_blank';
          anchor.rel = 'noopener noreferrer';
        }
        linksWrap.appendChild(anchor);
      });
      bottomRow.appendChild(linksWrap);
      body.appendChild(bottomRow);
    }

    article.appendChild(body);
    return article;
  });

  // Show newest projects first: sort by year descending (unknown years last),
  // keeping the original order within the same year (stable sort).
  cards.sort((a, b) => {
    const ya = parseInt(a.dataset.year, 10);
    const yb = parseInt(b.dataset.year, 10);
    return (isNaN(yb) ? -Infinity : yb) - (isNaN(ya) ? -Infinity : ya);
  });

  cards.forEach((card) => grid.appendChild(card));

  const termSelect = document.getElementById('student-project-filter-term');
  const courseSelect = document.getElementById('student-project-filter-course');

  const allTypes = Array.from(new Set(cards.map((card) => card.dataset.type).filter(Boolean))).sort();
  const allInstitutions = Array.from(new Set(cards.map((card) => card.dataset.institution).filter(Boolean))).sort();
  const allTerms = Array.from(new Set(cards.map((card) => card.dataset.term).filter(Boolean)))
    .sort((a, b) => {
      if (a === 'Not specified') return 1;
      if (b === 'Not specified') return -1;
      return b.localeCompare(a);
    });
  const allCourses = Array.from(new Set(cards.map((card) => card.dataset.courseTitle).filter(Boolean))).sort();

  /* Multi-choice filters (shared/multi-filter.js); an empty selection means all. */
  const MF = window.MultiFilter;
  const onFilterChange = () => applyFilters();
  const typeFilter = MF.create(typeSelect, allTypes, optionLabelFromSlug, onFilterChange);
  const institutionFilter = MF.create(institutionSelect, allInstitutions, tr, onFilterChange);
  const termFilter = termSelect ? MF.create(termSelect, allTerms, trTerm, onFilterChange) : null;
  const courseFilter = courseSelect ? MF.create(courseSelect, allCourses, tr, onFilterChange) : null;
  const filters = [typeFilter, institutionFilter, termFilter, courseFilter].filter(Boolean);

  /* URL presets accept one or several comma-separated values: ?term=2026 Spring,2025 Fall */
  const params = new URLSearchParams(window.location.search);
  typeFilter.set(MF.listParam(params, 'type', (v) => v.toLowerCase()));
  institutionFilter.set(MF.listParam(params, 'institution'));
  if (termFilter) termFilter.set(MF.listParam(params, 'term'));
  if (courseFilter) courseFilter.set(MF.listParam(params, 'course'));

  function syncUrl() {
    // Reflect the current filter state into the URL query string so the page
    // is deep-linkable (share this URL, land on the same view).
    const url = new URL(window.location.href);
    const set = (key, filter) => {
      const chosen = filter ? filter.values() : [];
      if (chosen.length) url.searchParams.set(key, chosen.join(','));
      else url.searchParams.delete(key);
    };
    set('type', typeFilter);
    set('institution', institutionFilter);
    set('term', termFilter);
    set('course', courseFilter);
    // Preserve any existing hash (deep link to a specific card).
    window.history.replaceState(null, '', url.pathname + url.search + url.hash);
  }

  function applyFilters() {
    let visible = 0;
    cards.forEach((card) => {
      const match = typeFilter.matches(card.dataset.type)
        && institutionFilter.matches(card.dataset.institution)
        && (!termFilter || termFilter.matches(card.dataset.term))
        && (!courseFilter || courseFilter.matches(card.dataset.courseTitle));
      card.hidden = !match;
      if (match) {
        visible += 1;
      }
    });

    status.textContent = IS_HE
      ? `מוצגים ${visible} מתוך ${cards.length} פרויקטים`
      : `Showing ${visible} of ${cards.length} projects`;
    syncUrl();
  }

  resetBtn.addEventListener('click', () => {
    filters.forEach((f) => f.set([]));
    MF.closeAll();
    applyFilters();
  });

  // Copy-link button: grabs the current URL (with filters + optional #card).
  const copyBtn = document.getElementById('student-project-copy-link');
  if (copyBtn) {
    copyBtn.addEventListener('click', async () => {
      const link = window.location.href;
      const originalLabel = copyBtn.textContent;
      const done = (msg) => {
        copyBtn.textContent = msg;
        setTimeout(() => { copyBtn.textContent = originalLabel; }, 1600);
      };
      try {
        if (navigator.clipboard && window.isSecureContext) {
          await navigator.clipboard.writeText(link);
          done(IS_HE ? 'הקישור הועתק' : 'Link copied');
        } else {
          const ta = document.createElement('textarea');
          ta.value = link;
          ta.style.position = 'fixed';
          ta.style.opacity = '0';
          document.body.appendChild(ta);
          ta.select();
          document.execCommand('copy');
          document.body.removeChild(ta);
          done(IS_HE ? 'הקישור הועתק' : 'Link copied');
        }
      } catch (_) {
        done(IS_HE ? 'ההעתקה נכשלה' : 'Copy failed');
      }
    });
  }

  // If the URL has a #project-slug hash, scroll it into view and briefly highlight.
  const targetHash = (window.location.hash || '').replace(/^#/, '');
  if (targetHash) {
    const target = document.getElementById(targetHash);
    if (target && target.classList.contains('student-project-card')) {
      // Clear any filter that would hide the linked card so it is always visible.
      filters.forEach((f) => f.set([]));
      applyFilters();
      setTimeout(() => {
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        target.classList.add('student-project-card--linked');
        setTimeout(() => target.classList.remove('student-project-card--linked'), 2400);
      }, 60);
    }
  }

  applyFilters();
})();
