import argparse
from invention_engine.server import serve
if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--host",default="127.0.0.1")
    p.add_argument("--port",type=int,default=8765)
    a=p.parse_args()
    serve(a.host,a.port)
