/* Invention Engine Dashboard — application bootstrap.
 * Vanilla JS: renders sidebar, section cards, tag legend and command palette. */
(function () {
  'use strict';

  function buildSidebar(container, sections) {
    if (!container) return;
    var current = InventionEngine.currentRoute().sectionId;
    var home = document.createElement('a');
    home.className = 'nav-item' + (!current ? ' active' : '');
    home.href = 'index.html';
    home.textContent = '◈ Dashboard';
    container.appendChild(home);

    sections.forEach(function (s) {
      var link = document.createElement('a');
      link.className = 'nav-item' + (s.id === current ? ' active' : '');
      link.href = pageForSection(s.id);
      link.innerHTML = '<span class="nav-id">' + s.id + '</span> ' + s.title;
      container.appendChild(link);
    });
  }

  function pageForSection(id) {
    var map = {
      '01':'overview.html','02':'concepts.html','03':'design.html','04':'visuals.html',
      '05':'architecture.html','06':'specification.html','07':'reality.html','08':'prototype.html',
      '09':'validation.html','10':'iteration.html','11':'references.html','12':'modules.html'
    };
    return map[id] || 'index.html';
  }

  function sectionCard(s) {
    var card = document.createElement('a');
    card.className = 'section-card';
    card.href = pageForSection(s.id);
    card.innerHTML =
      '<div class="section-head"><span class="section-id">' + s.id + '</span>' +
      '<h3>' + s.title + '</h3></div>' +
      '<p>' + s.purpose + '</p>' +
      '<div class="section-types">' + s.file_types.map(function (t){
        return '<code>' + t + '</code>'; }).join('') + '</div>';
    return card;
  }

  function renderDashboard(data) {
    var grid = document.getElementById('section-grid');
    if (grid) data.sections.forEach(function (s) { grid.appendChild(sectionCard(s)); });

    var tagBox = document.getElementById('tag-legend');
    if (tagBox) InventionEngine.renderTagLegend(tagBox, data.reality_tags);

    var cmdBox = document.getElementById('command-grid');
    if (cmdBox) InventionEngine.renderCommandGrid(cmdBox, data.commands);
  }

  function renderSectionPage(data) {
    var route = InventionEngine.currentRoute();
    var section = data.sections.find(function (s) { return s.id === route.sectionId; });
    var title = document.getElementById('page-title');
    var body = document.getElementById('page-body');
    if (!section || !body) return;
    if (title) title.textContent = section.id + ' — ' + section.title;

    var info = document.createElement('div');
    info.className = 'panel';
    info.innerHTML =
      '<h3>Purpose</h3><p>' + section.purpose + '</p>' +
      '<h3>Folder</h3><p><code>' + section.path + '/</code></p>' +
      '<h3>Expected file types</h3><p>' +
      section.file_types.map(function (t){ return '<code>' + t + '</code>'; }).join(' ') + '</p>';
    body.appendChild(info);

    var note = document.createElement('div');
    note.className = 'panel truth-note';
    note.innerHTML = '<h3>Visual Truth reminder</h3>' +
      '<p>Preserve approved geometry and component identity. Never fabricate dimensions; ' +
      'label speculative claims with the appropriate reality tag.</p>';
    body.appendChild(note);
  }

  document.addEventListener('DOMContentLoaded', async function () {
    var data = await InventionEngine.loadManifest();
    buildSidebar(document.getElementById('ie-nav'), data.sections);

    if (document.body.dataset.page === 'index') {
      renderDashboard(data);
    } else {
      renderSectionPage(data);
    }
    var year = document.getElementById('ie-year');
    if (year) year.textContent = new Date().getFullYear();
  });
})();
