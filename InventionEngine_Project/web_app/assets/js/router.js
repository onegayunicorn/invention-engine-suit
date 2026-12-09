/* Minimal hash router mapping pages to section ids. */
InventionEngine.routes = {
  'index':        { sectionId: null,   title: 'Dashboard' },
  'overview':     { sectionId: '01', title: 'Invention Overview' },
  'concepts':      { sectionId: '02', title: 'Concept Exploration' },
  'design':        { sectionId: '03', title: 'Selected Design' },
  'visuals':       { sectionId: '04', title: 'Visual Deliverables' },
  'architecture':  { sectionId: '05', title: 'Component Architecture' },
  'specification':{ sectionId: '06', title: 'Technical Specification' },
  'reality':      { sectionId: '07', title: 'Reality Assessment' },
  'prototype':    { sectionId: '08', title: 'Prototype Development' },
  'validation':   { sectionId: '09', title: 'Validation' },
  'iteration':     { sectionId: '10', title: 'Next Iteration' },
  'references':   { sectionId: '11', title: 'References' },
  'modules':       { sectionId: '12', title: 'Modules' }
};

InventionEngine.currentRoute = function () {
  var page = document.body.dataset.page || 'index';
  return InventionEngine.routes[page] || InventionEngine.routes.index;
};
