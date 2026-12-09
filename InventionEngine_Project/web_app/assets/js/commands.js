/* Operating command palette (Master Identity section 5). */
InventionEngine.renderCommandGrid = function (container, commands) {
  if (!container) return;
  var grid = document.createElement('div');
  grid.className = 'command-grid';
  (commands || []).forEach(function (c) {
    var card = document.createElement('button');
    card.type = 'button';
    card.className = 'command-card';
    card.innerHTML = '<span class="command-name">' + c.command + '</span>' +
                     '<span class="command-fn">' + c.function + '</span>';
    card.addEventListener('click', function () {
      InventionEngine.toast(c.command + ' — ' + c.function + ' (placeholder command; connect to a workflow)');
    });
    grid.appendChild(card);
  });
  container.appendChild(grid);
};

InventionEngine.toast = function (message) {
  var t = document.createElement('div');
  t.className = 'ie-toast';
  t.textContent = message;
  document.body.appendChild(t);
  setTimeout(function () { t.classList.add('show'); }, 10);
  setTimeout(function () { t.classList.remove('show'); setTimeout(function(){ t.remove(); }, 300); }, 2600);
};
