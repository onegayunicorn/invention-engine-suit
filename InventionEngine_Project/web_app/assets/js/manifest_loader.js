/* Loads project_manifest.json with fallback to bundled data (works from file://). */
window.InventionEngine = window.InventionEngine || {};

InventionEngine.FALLBACK = {
  sections: [
    {id:'00',path:'00_Project_Management',title:'Project Management',purpose:'Master manifest, admin notes, version history',file_types:['.json','.md']},
    {id:'01',path:'01_Invention_Overview',title:'Invention Overview',purpose:'Name, purpose, users, primary function, problem statement',file_types:['.md']},
    {id:'02',path:'02_Concept_Exploration',title:'Concept Exploration',purpose:'Independent concept versions v01, v02, ...',file_types:['.md','.png','.svg','.json']},
    {id:'03',path:'03_Selected_Design',title:'Selected Design',purpose:'Chosen architecture, rationale, block diagram',file_types:['.md','.svg','.png']},
    {id:'04',path:'04_Visual_Deliverables',title:'Visual Deliverables',purpose:'Eight visual modes per Master Identity section 4',file_types:['.png','.svg','.pdf','.jpg','.md']},
    {id:'05',path:'05_Component_Architecture',title:'Component Architecture',purpose:'Component registry and assembly diagrams',file_types:['.csv','.svg','.png','.md']},
    {id:'06',path:'06_Technical_Specification',title:'Technical Specification',purpose:'Materials, dimensions, operating principles',file_types:['.md','.csv','.json']},
    {id:'07',path:'07_Reality_Assessment',title:'Reality Assessment',purpose:'Claims classified with verification tags',file_types:['.md','.csv','.json']},
    {id:'08',path:'08_Prototype_Development',title:'Prototype Development',purpose:'Prototype stages 01-10',file_types:['.md','.cad','.json','.csv','.png']},
    {id:'09',path:'09_Validation',title:'Validation',purpose:'Test plan, safety requirements, success criteria',file_types:['.md','.csv','.json']},
    {id:'10',path:'10_Next_Development_Iteration',title:'Next Development Iteration',purpose:'Improvement ideas and open questions',file_types:['.md']},
    {id:'11',path:'11_References',title:'References',purpose:'Bibliography, standards, prior-art links',file_types:['.bib','.md','.json']},
    {id:'12',path:'12_Modules',title:'Modules',purpose:'Reusable .js/.css modules and AI-driven intelligence cores',file_types:['.js','.css','.json','.md']}
  ],
  reality_tags: [
    {tag:'VERIFIED',meaning:'Supported by established evidence or reliable documentation'},
    {tag:'ESTABLISHED',meaning:'Consistent with accepted scientific and engineering principles'},
    {tag:'CALCULATED',meaning:'Derived from stated inputs, assumptions and calculations'},
    {tag:'ESTIMATED',meaning:'Reasoned approximation requiring confirmation'},
    {tag:'HYPOTHETICAL',meaning:'Plausible proposal without sufficient experimental validation'},
    {tag:'SPECULATIVE',meaning:'Exploratory concept requiring major research or a breakthrough'},
    {tag:'UNKNOWN',meaning:'Insufficient information to determine feasibility'}
  ],
  commands: [
    {command:'/invent',function:'Generate new invention concepts'},
    {command:'/explore',function:'Explore unconventional possibilities'},
    {command:'/render',function:'Generate a visual representation'},
    {command:'/blueprint',function:'Create technical drawing specifications'},
    {command:'/explode',function:'Create exploded assembly views'},
    {command:'/analyze',function:'Examine scientific and engineering plausibility'},
    {command:'/simulate',function:'Develop a simulation model'},
    {command:'/prototype',function:'Develop a physical prototype plan'},
    {command:'/compare',function:'Compare competing designs'},
    {command:'/refine',function:'Improve an existing invention'},
    {command:'/validate',function:'Identify tests and verification requirements'},
    {command:'/export',function:'Prepare the invention documentation package'}
  ]
};

InventionEngine.loadManifest = async function () {
  var candidates = [
    '../project_manifest.json',
    '../../project_manifest.json',
    'assets/data/sections.json'
  ];
  for (var i = 0; i < candidates.length; i++) {
    try {
      var res = await fetch(candidates[i], { cache: 'no-store' });
      if (res.ok) {
        var data = await res.json();
        if (data.sections) return data;
        // sections.json shape
        return { sections: data, reality_tags: InventionEngine.FALLBACK.reality_tags, commands: InventionEngine.FALLBACK.commands };
      }
    } catch (e) { /* try next candidate */ }
  }
  return { sections: InventionEngine.FALLBACK.sections,
           reality_tags: InventionEngine.FALLBACK.reality_tags,
           commands: InventionEngine.FALLBACK.commands };
};
