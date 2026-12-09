/* Reality tag rendering helpers. */
InventionEngine.tagStyles = {
  VERIFIED: 'tag-verified', ESTABLISHED: 'tag-established', CALCULATED: 'tag-calculated',
  ESTIMATED: 'tag-estimated', HYPOTHETICAL: 'tag-hypothetical',
  SPECULATIVE: 'tag-speculative', UNKNOWN: 'tag-unknown'
};

InventionEngine.renderTagBadge = function (tag, meaning) {
  var span = document.createElement('span');
  span.className = 'ie-tag ' + (InventionEngine.tagStyles[tag] || 'tag-unknown');
  span.textContent = '[' + tag + ']';
  if (meaning) { span.title = meaning; }
  return span;
};

InventionEngine.renderTagLegend = function (container, tags) {
  if (!container) return;
  var list = document.createElement('div');
  list.className = 'tag-legend';
  (tags || []).forEach(function (t) {
    var row = document.createElement('div');
    row.className = 'tag-row';
    row.appendChild(InventionEngine.renderTagBadge(t.tag, t.meaning));
    var def = document.createElement('span');
    def.className = 'tag-def';
    def.textContent = t.meaning;
    row.appendChild(def);
    list.appendChild(row);
  });
  container.appendChild(list);
};
