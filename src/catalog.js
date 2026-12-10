(() => {
  'use strict';

  const byId = id => document.getElementById(id);
  const registry = JSON.parse(byId('catalog-data').textContent);
  const {resources, schema_version, updated_at} = registry;
  const byResourceId = new Map(resources.map(resource => [resource.id, resource]));
  const storageKey = 'ufb-pins-v1';
  const query = byId('query');
  const filterPanel = query.closest('.filters');
  const controls = filterPanel.closest('.catalog-controls');
  const catalog = byId('catalog');
  const categoryMenu = byId('category-menu');
  const sidebar = categoryMenu.closest('.catalog-sidebar');
  const contentMenu = byId('content-menu');
  const content = byId('content');
  const contentShortcuts = [...contentMenu.querySelectorAll('[data-content-value]')];
  const useCase = byId('use-case');
  const useCaseShortcuts = [...filterPanel.querySelectorAll('[data-use-case]')];
  const linkCategories = new Map(
    [...categoryMenu.querySelectorAll('[data-category]')].map(item => [item.dataset.category, item]),
  );
  const resourceLinks = new Map(
    [...categoryMenu.querySelectorAll('[data-resource-link]')].map(item => [item.dataset.resourceLink, item]),
  );
  const wideLayout = window.matchMedia('(min-width: 850px)');
  const favorites = byId('only-pins');
  const compact = byId('compact');
  const exportJson = byId('export-json');
  const exportCsv = byId('export-csv');
  const exportBookmarks = byId('export-bookmarks');
  const emptyAction = byId('empty-action');
  const normalise = value => value.toLocaleLowerCase('fi').normalize('NFD').replace(/[\u0300-\u036f]/g, '');

  const filters = Object.entries({
    category: 'category',
    format: 'formats',
    content: 'contents',
    access: 'access',
    rights: 'rights_level',
    'use-case': 'use_cases',
    instrument: 'instruments',
    'resource-type': 'resource_types',
    priority: 'priority',
    verification: 'verified',
  }).map(([id, field]) => ({control: byId(id), field}));

  const sections = [...catalog.querySelectorAll('.resource-section')].map(section => ({
    element: section,
    sidebarCategory: linkCategories.get(section.querySelector('h2').id),
    count: section.querySelector('.count'),
    cards: [...section.querySelectorAll('.resource')].map(element => {
      const resource = byResourceId.get(element.dataset.resourceId);
      const {name, url, category, genres, formats, contents, scope, description, rights, access} = resource;
      const metadata = [...element.querySelectorAll('.detail-body dd, .use-case-meta')].map(node => node.textContent);
      return {
        element,
        resource,
        sidebarLink: resourceLinks.get(resource.id),
        pin: element.querySelector('.pin'),
        details: element.querySelector('.resource-details'),
        searchText: normalise([name, url, category, ...genres, ...formats, ...contents, scope, description,
          rights, access, ...metadata].join(' ')),
      };
    }),
  }));

  let pins = new Set();
  let onlyPins = false;
  let shown = [];
  try {
    const saved = JSON.parse(localStorage.getItem(storageKey) || '[]');
    if (Array.isArray(saved)) pins = new Set(saved.filter(id => byResourceId.has(id)));
  } catch {
    // The catalog can still keep favorites in memory when storage is unavailable.
  }

  function renderChips() {
    const chips = byId('filter-chips');
    const active = [];
    if (query.value.trim()) active.push([query, 'Haku: ' + query.value.trim()]);
    for (const {control} of filters) {
      if (control.value) {
        const label = control.labels[0].textContent;
        active.push([control, label + ': ' + control.selectedOptions[0].textContent]);
      }
    }
    if (onlyPins) active.push([favorites, 'Vain suosikit']);

    chips.replaceChildren(...active.map(([control, label]) => {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'chip';
      button.textContent = label + ' ×';
      button.setAttribute('aria-label', 'Poista rajaus: ' + label);
      button.addEventListener('click', () => {
        if (control === favorites) onlyPins = false;
        else control.value = '';
        render();
        query.focus();
      });
      return button;
    }));
    byId('active-filters').hidden = active.length === 0;
  }

  function render() {
    const words = normalise(query.value).trim().split(/\s+/).filter(Boolean);
    const activeFilters = filters
      .map(({control, field}) => ({value: control.value, field}))
      .filter(({value}) => value);
    shown = [];

    for (const section of sections) {
      let count = 0;
      for (const {element, resource, sidebarLink, searchText, pin} of section.cards) {
        const pinned = pins.has(resource.id);
        const matches = (!onlyPins || pinned) && words.every(word => searchText.includes(word))
          && activeFilters.every(({value, field}) => {
            const entry = resource[field];
            if (field === 'use_cases' && value === 'analysis-development') {
              return entry?.includes('analysis') || entry?.includes('development');
            }
            return Array.isArray(entry) ? entry.includes(value) : String(entry) === value;
          });
        element.hidden = !matches;
        sidebarLink.hidden = !matches;
        pin.setAttribute('aria-pressed', String(pinned));
        pin.textContent = pinned ? '★ Suosikki' : '☆ Suosikki';
        if (matches) {
          shown.push(resource);
          count++;
        }
      }
      section.element.hidden = count === 0;
      section.count.textContent = count === 1 ? '1 lähde' : count + ' lähdettä';
      section.sidebarCategory.hidden = count === 0;
      section.sidebarCategory.querySelector('.nav-count').textContent = count;
    }

    const noResults = shown.length === 0;
    categoryMenu.hidden = noResults;
    for (const button of contentShortcuts) {
      button.setAttribute('aria-pressed', String(button.dataset.contentValue === content.value));
    }
    for (const button of useCaseShortcuts) {
      button.setAttribute('aria-pressed', String(button.dataset.useCase === useCase.value));
    }
    const noFavorites = onlyPins && pins.size === 0;
    const pinCount = pins.size === 1 ? '1 suosikki' : pins.size + ' suosikkia';
    const resultCount = shown.length + ' / ' + resources.length + ' lähdettä · ' + pinCount;
    byId('result-count').textContent = noFavorites
      ? 'Suosikkeja ei ole vielä tallennettu.'
      : noResults ? 'Ei hakuehtoja vastaavia lähteitä.' : resultCount;
    byId('empty').hidden = !noResults;
    byId('empty-message').textContent = noFavorites
      ? 'Merkitse lähde suosikiksi sen Suosikki-painikkeella.'
      : 'Kokeile toista hakusanaa tai väljennä rajauksia.';
    emptyAction.textContent = noFavorites ? 'Poista suosikkirajaus' : 'Tyhjennä rajaukset';
    favorites.setAttribute('aria-pressed', String(onlyPins));
    exportJson.disabled = noResults;
    exportCsv.disabled = noResults;
    exportBookmarks.disabled = noResults;
    renderChips();
  }

  function clearFilters() {
    query.value = '';
    for (const {control} of filters) control.value = '';
    onlyPins = false;
    render();
  }

  function reset() {
    clearFilters();
    query.focus();
  }

  query.addEventListener('input', render);
  for (const {control} of filters) control.addEventListener('change', render);
  for (const [buttons, key, control] of [[contentShortcuts, 'contentValue', content], [useCaseShortcuts, 'useCase', useCase]]) {
    for (const button of buttons) {
      button.addEventListener('click', () => {
        const value = button.dataset[key];
        control.value = control.value === value ? '' : value;
        render();
      });
    }
  }
  function updateSidebar() {
    categoryMenu.open = wideLayout.matches;
    contentMenu.open = wideLayout.matches;
  }

  function measurePinnedControls() {
    const controlsHeight = controls.offsetHeight;
    const mobileSidebarHeight = wideLayout.matches ? 0 : sidebar.offsetHeight;
    const {style} = document.documentElement;
    style.setProperty('--controls-height', controlsHeight + 'px');
    style.setProperty('--mobile-sidebar-height', mobileSidebarHeight + 'px');
  }

  wideLayout.addEventListener('change', updateSidebar);
  categoryMenu.addEventListener('click', event => {
    if (!wideLayout.matches && event.target.closest('.category-jump') &&
        !event.ctrlKey && !event.metaKey && !event.shiftKey && !event.altKey) {
      categoryMenu.open = false;
      measurePinnedControls();
    }
  });
  byId('reset').addEventListener('click', reset);
  emptyAction.addEventListener('click', () => {
    if (onlyPins && pins.size === 0) {
      onlyPins = false;
      render();
      favorites.focus();
    } else {
      reset();
    }
  });
  favorites.addEventListener('click', () => {
    onlyPins = !onlyPins;
    render();
  });
  compact.addEventListener('click', () => {
    const isCompact = compact.getAttribute('aria-pressed') !== 'true';
    compact.setAttribute('aria-pressed', String(isCompact));
    for (const section of sections) {
      for (const {details} of section.cards) details.open = !isCompact;
    }
  });
  catalog.addEventListener('click', event => {
    const connection = event.target.closest('a[data-related]');
    if (connection && !event.ctrlKey && !event.metaKey && !event.shiftKey && !event.altKey) {
      const destination = byId('r-' + connection.dataset.related);
      if (destination.hidden) clearFilters();
      return;
    }
    const button = event.target.closest('button[data-pin]');
    if (!button) return;
    const id = button.dataset.pin;
    if (pins.has(id)) pins.delete(id);
    else pins.add(id);
    try {
      localStorage.setItem(storageKey, JSON.stringify([...pins]));
    } catch {
      // The change stays available for this visit.
    }
    render();
    if (button.closest('.resource').hidden) favorites.focus();
  });

  function download(name, mime, content) {
    const url = URL.createObjectURL(new Blob([content], {type: mime}));
    const anchor = document.createElement('a');
    anchor.href = url;
    anchor.download = name;
    document.body.appendChild(anchor);
    anchor.click();
    anchor.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);

    const menu = document.querySelector('.export-menu');
    menu.open = false;
    menu.querySelector('summary').focus();
  }

  exportJson.addEventListener('click', () => {
    const selection = {schema_version, updated_at, resources: shown};
    download('nuottiresurssit-valinta.json', 'application/json;charset=utf-8', JSON.stringify(selection, null, 2));
  });

  const csvCell = value => '"' + String(Array.isArray(value) ? value.join(' | ') : value ?? '').replace(/"/g, '""') + '"';
  exportCsv.addEventListener('click', () => {
    const keys = ['id', 'name', 'url', 'category', 'genres', 'formats', 'contents', 'access', 'rights_level',
      'priority', 'verified', 'checked_at', 'scope', 'description', 'rights', 'reference_url', 'data_url'];
    const extraKeys = ['use_cases', 'instruments', 'resource_types', 'topics', 'access_details', 'provenance',
      'links', 'verification', 'relations'];
    const rows = [[...keys, ...extraKeys].map(csvCell).join(';')];
    for (const resource of shown) {
      const values = [...keys.map(key => resource[key]), ...extraKeys.map(key => JSON.stringify(resource[key]))];
      rows.push(values.map(csvCell).join(';'));
    }
    download('nuottiresurssit-valinta.csv', 'text/csv;charset=utf-8', '\uFEFF' + rows.join('\r\n'));
  });

  exportBookmarks.addEventListener('click', () => {
    const escapeHtml = value => value.replace(/[&<>"]/g, character => ({
      '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;',
    })[character]);
    const folders = new Map();
    for (const resource of shown) {
      if (!folders.has(resource.category)) folders.set(resource.category, []);
      folders.get(resource.category).push(resource);
    }

    const lines = [
      '<!DOCTYPE NETSCAPE-Bookmark-file-1>',
      '<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">',
      '<TITLE>Nuottinokkaeläin</TITLE>',
      '<H1>Nuottinokkaeläin</H1>',
      '<DL><p>',
      '    <DT><H3>Nuottinokkaeläin</H3>',
      '    <DL><p>',
    ];
    for (const [category, entries] of folders) {
      lines.push('        <DT><H3>' + escapeHtml(category) + '</H3>', '        <DL><p>');
      for (const {url, name} of entries) {
        lines.push('            <DT><A HREF="' + escapeHtml(url) + '">' + escapeHtml(name) + '</A>');
      }
      lines.push('        </DL><p>');
    }
    lines.push('    </DL><p>', '</DL><p>', '');
    download('nuottinokkaelain-kirjanmerkit.html', 'text/html;charset=utf-8', lines.join('\n'));
  });

  updateSidebar();
  render();
  document.documentElement.classList.add('js');
  measurePinnedControls();
  const controlsObserver = new ResizeObserver(measurePinnedControls);
  controlsObserver.observe(controls);
  controlsObserver.observe(sidebar);
})();
