import json
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from urllib.parse import urlparse,unquote
from .database import Store
from .engine import explore,markdown,CLASSIFICATIONS
from .visuals import diagram
ROOT=Path(__file__).resolve().parent.parent; STATIC=ROOT/"static"; store=Store(ROOT/"data/invention_engine.sqlite3")
class Handler(SimpleHTTPRequestHandler):
 def __init__(self,*a,**kw):super().__init__(*a,directory=str(STATIC),**kw)
 def log_message(self,fmt,*args):print("[HTTP]",fmt%args)
 def sendj(self,x,status=200):
  b=json.dumps(x,ensure_ascii=False).encode();self.send_response(status);self.send_header("Content-Type","application/json; charset=utf-8");self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
 def body(self):
  n=int(self.headers.get("Content-Length","0"))
  if n>2_000_000:raise ValueError("Request body exceeds 2 MB")
  return json.loads(self.rfile.read(n) or b"{}")
 def do_GET(self):
  path=urlparse(self.path).path
  if path=="/api/projects":return self.sendj(store.list())
  if path=="/api/classifications":return self.sendj(CLASSIFICATIONS)
  if path.startswith("/api/projects/"):
   bits=path.split("/");pid=unquote(bits[3]);p=store.get(pid)
   if not p:return self.sendj({"error":"Project not found"},404)
   if len(bits)>4 and bits[4]=="diagram":
    b=diagram(p).encode();self.send_response(200);self.send_header("Content-Type","image/svg+xml");self.send_header("Content-Length",str(len(b)));self.end_headers();return self.wfile.write(b)
   return self.sendj(p)
  return super().do_GET()
 def do_POST(self):
  path=urlparse(self.path).path
  try:
   x=self.body()
   if path=="/api/projects":return self.sendj(store.create(x),201)
   if path=="/api/import":return self.sendj(store.import_data(x),201)
   if path.startswith("/api/projects/"):
    bits=path.split("/");pid=unquote(bits[3])
    if not store.get(pid):return self.sendj({"error":"Project not found"},404)
    if path.endswith("/explore"):return self.sendj(store.add_concepts(pid,explore(store.get(pid)["brief"],store.get(pid)["purpose"])))
    if path.endswith("/components"):return self.sendj(store.add_component(pid,x),201)
    if path.endswith("/claims"):return self.sendj(store.add_claim(pid,x),201)
    if path.endswith("/select-concept"):
     p=store.select(pid,int(x.get("concept_id",0)));return self.sendj(p or {"error":"Concept not found"},200 if p else 404)
    if path.endswith("/snapshot"):
     r=store.snapshot(pid,x.get("label","Design checkpoint"));return self.sendj(r,201)
    if path.endswith("/export"):
     p=store.get(pid)
     if x.get("format")=="markdown":return self.sendj({"filename":pid+".md","content":markdown(p)})
     return self.sendj(p)
   return self.sendj({"error":"Endpoint not found"},404)
  except (ValueError,KeyError,TypeError) as e:return self.sendj({"error":str(e)},400)
  except Exception as e:return self.sendj({"error":str(e)},500)
 def do_PUT(self):
  path=urlparse(self.path).path
  if path.startswith("/api/projects/"):
   try:
    pid=unquote(path.split("/")[3]);p=store.update(pid,self.body());return self.sendj(p or {"error":"Project not found"},200 if p else 404)
   except Exception as e:return self.sendj({"error":str(e)},400)
  return self.sendj({"error":"Endpoint not found"},404)
def serve(host="127.0.0.1",port=8765):
 s=ThreadingHTTPServer((host,port),Handler);print(f"INVENTION ENGINE: http://{host}:{port}")
 try:s.serve_forever()
 except KeyboardInterrupt:print("Stopping server")
 finally:s.server_close()
