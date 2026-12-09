/* ============================================================
 * Invention Engine — Core_Module (placeholder boilerplate)
 * Role: data handling, manifest loading, shared UI interaction.
 * Exposes: window.InventionEngine.CoreModule
 * Expected file types: .js .css .json .md
 * ============================================================ */
(function (global) {
  'use strict';

  var CoreModule = {
    name: 'Core_Module',
    version: '0.1.0',
    config: { manifestPath: '../../project_manifest.json' },

    init: function () {
      // TODO: attach event handlers and initialize shared UI state.
      console.log('[Core_Module] initialized v' + this.version);
    },

    loadManifest: function () {
      var self = this;
      return fetch(this.config.manifestPath)
        .then(function (r) { return r.ok ? r.json() : null; })
        .catch(function () { return null; })
        .then(function (data) {
          self.manifest = data || { sections: [], modules: [] };
          return self.manifest;
        });
    },

    renderSectionTree: function (container, sections) {
      if (!container) return;
      var ul = document.createElement('ul');
      (sections || []).forEach(function (s) {
        var li = document.createElement('li');
        li.textContent = s.id + ' — ' + s.title + ' (' + s.path + ')';
        ul.appendChild(li);
      });
      container.appendChild(ul);
    },

    helpers: {
      el: function (tag, attrs, children) {
        var node = document.createElement(tag);
        Object.keys(attrs || {}).forEach(function (k) { node.setAttribute(k, attrs[k]); });
        (children || []).forEach(function (c) { node.appendChild(typeof c === 'string' ? document.createTextNode(c) : c); });
        return node;
      },
      slugify: function (text) {
        return String(text).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/(^-|-$)/g, '');
      }
    }
  };

  global.InventionEngine = global.InventionEngine || {};
  global.InventionEngine.CoreModule = CoreModule;
})(window);
