import sqlite3, json, uuid
from pathlib import Path
from datetime import datetime, timezone
from contextlib import contextmanager

def stamp(): return datetime.now(timezone.utc).isoformat(timespec="seconds")
SCHEMA = """
PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS projects(id TEXT PRIMARY KEY,name TEXT NOT NULL,brief TEXT NOT NULL DEFAULT '',purpose TEXT NOT NULL DEFAULT '',status TEXT NOT NULL DEFAULT 'concept',selected_concept TEXT NOT NULL DEFAULT '',design_dna TEXT NOT NULL DEFAULT '{}',created_at TEXT NOT NULL,updated_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS concepts(id INTEGER PRIMARY KEY AUTOINCREMENT,project_id TEXT NOT NULL,name TEXT NOT NULL,mechanism TEXT NOT NULL,advantages TEXT NOT NULL,risks TEXT NOT NULL,confidence TEXT NOT NULL DEFAULT 'HYPOTHETICAL',selected INTEGER NOT NULL DEFAULT 0,created_at TEXT NOT NULL,FOREIGN KEY(project_id) REFERENCES projects(id) ON DELETE CASCADE);
CREATE TABLE IF NOT EXISTS components(id INTEGER PRIMARY KEY AUTOINCREMENT,project_id TEXT NOT NULL,code TEXT NOT NULL,name TEXT NOT NULL,role TEXT NOT NULL,interface TEXT NOT NULL DEFAULT '',material TEXT NOT NULL DEFAULT 'UNSPECIFIED',dimensions TEXT NOT NULL DEFAULT 'Not specified',status TEXT NOT NULL DEFAULT 'PROPOSED',UNIQUE(project_id,code),FOREIGN KEY(project_id) REFERENCES projects(id) ON DELETE CASCADE);
CREATE TABLE IF NOT EXISTS claims(id INTEGER PRIMARY KEY AUTOINCREMENT,project_id TEXT NOT NULL,statement TEXT NOT NULL,classification TEXT NOT NULL DEFAULT 'UNKNOWN',basis TEXT NOT NULL DEFAULT '',source TEXT NOT NULL DEFAULT '',reviewed_at TEXT NOT NULL,FOREIGN KEY(project_id) REFERENCES projects(id) ON DELETE CASCADE);
CREATE TABLE IF NOT EXISTS revisions(id INTEGER PRIMARY KEY AUTOINCREMENT,project_id TEXT NOT NULL,label TEXT NOT NULL,snapshot TEXT NOT NULL,created_at TEXT NOT NULL,FOREIGN KEY(project_id) REFERENCES projects(id) ON DELETE CASCADE);
"""
class Store:
 def __init__(self,path):
  self.path=Path(path); self.path.parent.mkdir(parents=True,exist_ok=True)
  with self.db() as d: d.executescript(SCHEMA)
 @contextmanager
 def db(self):
  d=sqlite3.connect(self.path); d.row_factory=sqlite3.Row; d.execute("PRAGMA foreign_keys=ON")
  try: yield d; d.commit()
  except: d.rollback(); raise
  finally: d.close()
 def list(self):
  with self.db() as d: return [dict(x) for x in d.execute("SELECT * FROM projects ORDER BY updated_at DESC")]
 def create(self,x):
  t=stamp(); pid="INV-"+uuid.uuid4().hex[:10].upper()
  with self.db() as d: d.execute("INSERT INTO projects(id,name,brief,purpose,created_at,updated_at) VALUES(?,?,?,?,?,?)",(pid,x.get("name","Untitled invention").strip() or "Untitled invention",x.get("brief",""),x.get("purpose",""),t,t))
  return self.get(pid)
 def get(self,pid):
  with self.db() as d:
   r=d.execute("SELECT * FROM projects WHERE id=?",(pid,)).fetchone()
   if not r:return None
   p=dict(r); p["design_dna"]=json.loads(p["design_dna"])
   for table in ("concepts","components","claims","revisions"):
    p[table]=[dict(x) for x in d.execute(f"SELECT * FROM {table} WHERE project_id=? ORDER BY id DESC",(pid,))]
    if table=="revisions":
     for x in p[table]: x["snapshot"]=json.loads(x["snapshot"])
   return p
 def update(self,pid,x):
  allowed={k:v for k,v in x.items() if k in {"name","brief","purpose","status","selected_concept"}}
  if "design_dna" in x: allowed["design_dna"]=json.dumps(x["design_dna"],ensure_ascii=False)
  if not allowed:return self.get(pid)
  allowed["updated_at"]=stamp()
  with self.db() as d:
   c=d.execute("UPDATE projects SET "+",".join(k+"=?" for k in allowed)+" WHERE id=?",(*allowed.values(),pid))
   if not c.rowcount:return None
  return self.get(pid)
 def add_concepts(self,pid,items):
  with self.db() as d:
   for x in items:d.execute("INSERT INTO concepts(project_id,name,mechanism,advantages,risks,confidence,created_at) VALUES(?,?,?,?,?,?,?)",(pid,x["name"],x["mechanism"],x["advantages"],x["risks"],x.get("confidence","HYPOTHETICAL"),stamp()))
   d.execute("UPDATE projects SET updated_at=? WHERE id=?",(stamp(),pid))
  return self.get(pid)
 def select(self,pid,cid):
  with self.db() as d:
   if not d.execute("SELECT id FROM concepts WHERE id=? AND project_id=?",(cid,pid)).fetchone():return None
   d.execute("UPDATE concepts SET selected=0 WHERE project_id=?",(pid,)); d.execute("UPDATE concepts SET selected=1 WHERE id=?",(cid,))
   d.execute("UPDATE projects SET selected_concept=?,updated_at=? WHERE id=?",(str(cid),stamp(),pid))
  return self.get(pid)
 def add_component(self,pid,x):
  with self.db() as d:
   c=d.execute("INSERT INTO components(project_id,code,name,role,interface,material,dimensions,status) VALUES(?,?,?,?,?,?,?,?)",(pid,x["code"],x["name"],x["role"],x.get("interface",""),x.get("material","UNSPECIFIED"),x.get("dimensions","Not specified"),x.get("status","PROPOSED")))
   return dict(d.execute("SELECT * FROM components WHERE id=?",(c.lastrowid,)).fetchone())
 def add_claim(self,pid,x):
  with self.db() as d:
   c=d.execute("INSERT INTO claims(project_id,statement,classification,basis,source,reviewed_at) VALUES(?,?,?,?,?,?)",(pid,x["statement"],x.get("classification","UNKNOWN"),x.get("basis",""),x.get("source",""),stamp()))
   return dict(d.execute("SELECT * FROM claims WHERE id=?",(c.lastrowid,)).fetchone())
 def snapshot(self,pid,label):
  p=self.get(pid)
  if not p:return None
  p.pop("revisions",None)
  with self.db() as d:
   c=d.execute("INSERT INTO revisions(project_id,label,snapshot,created_at) VALUES(?,?,?,?)",(pid,label,json.dumps(p,ensure_ascii=False),stamp()))
   return dict(d.execute("SELECT * FROM revisions WHERE id=?",(c.lastrowid,)).fetchone())
 def import_data(self,x):
  p=x.get("project",x); n=self.create({"name":p.get("name","Imported invention"),"brief":p.get("brief",""),"purpose":p.get("purpose","")}); pid=n["id"]
  if p.get("design_dna"):self.update(pid,{"design_dna":p["design_dna"]})
  for c in p.get("components",[]):
   try:self.add_component(pid,c)
   except sqlite3.IntegrityError:pass
  for c in p.get("claims",[]):self.add_claim(pid,c)
  for c in p.get("concepts",[]):self.add_concepts(pid,[c])
  return self.get(pid)
