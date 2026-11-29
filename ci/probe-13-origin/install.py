"""Install the -13 origin probe (P0 probe Branch B). Root: the framework checkout (stacks on command-error-trace: install 2A first)."""
import pathlib,json,hashlib,argparse
O=pathlib.Path(__file__).resolve().parent
PIN='d54fe4c3811cb48dae3d5dac52091d1d8193e876cfec1496f74cf5aaf6fe2f4a'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None
def install(root,check=False):
 root=pathlib.Path(root).resolve();sp=O/"install-spec.json"
 if sha(sp)!=PIN:raise ValueError("Probe13Origin install manifest differs")
 spec=json.loads(sp.read_text(encoding="utf-8"));pending=[]
 for name,digest in spec["required"].items():
  if name in {f["path"] for f in spec["files"]}:
   # The prerequisite IS the target (this probe stacks on 2A by rewriting the
   # 2A-installed .mm): the files loop below accepts before or after, so the
   # required check must not reject the installed (after) state, or reinstalls
   # could never be idempotent. The drift check still refuses anything else.
   continue
  if sha(root/name)!=digest:raise ValueError("Probe13Origin prerequisite differs: "+name)
 for f in spec["files"]:
  p=root/f["path"];got=sha(p);raw=f["after"].encode()
  if p.is_symlink() or got not in (f["before_sha256"],f["after_sha256"]):raise ValueError("Probe13Origin integration drift: "+f["path"])
  if hashlib.sha256(raw).hexdigest()!=f["after_sha256"]:raise ValueError("Probe13Origin corrupt payload")
  if got!=f["after_sha256"]:pending.append((p,got,raw))
 for p,got,raw in pending:
  if sha(p)!=got:raise ValueError("Probe13Origin target changed during preflight")
 if not check:
  for p,got,raw in pending:p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(raw)
 return {"check_only":check,"files":{**spec["required"],**{f["path"]:f["after_sha256"] for f in spec["files"]}},"pending":len(pending)}
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("root");p.add_argument("--check",action="store_true");a=p.parse_args();print(json.dumps(install(a.root,a.check),indent=2))
