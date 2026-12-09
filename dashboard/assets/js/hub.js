const dataEl = document.getElementById('hub-data');
const data = JSON.parse(dataEl.textContent);

const grid = document.getElementById('app-grid');
data.apps.forEach(app => {
  const a = document.createElement('a');
  a.className = 'card';
  a.href = app.href;
  a.innerHTML = `<span class="kind">${app.kind}</span><h3>${app.name}</h3><p>${app.description}</p><code class="run">$ ${app.run}</code>`;
  grid.appendChild(a);
});

const legend = document.getElementById('tag-legend');
data.tags.forEach(t => {
  const row = document.createElement('div');
  row.className = 'tag-row';
  row.innerHTML = `<span class="tag ${t.cls}">[${t.tag}]</span><span class="tag-def">${t.meaning}</span>`;
  legend.appendChild(row);
});

const cmd = document.getElementById('cmd-grid');
data.commands.forEach(c => {
  const d = document.createElement('div');
  d.className = 'cmd';
  d.innerHTML = `<b>${c.command}</b><span>${c.function}</span>`;
  cmd.appendChild(d);
});
