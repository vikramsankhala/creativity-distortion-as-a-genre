import os,re,json,subprocess,glob,base64,shutil,sys,tempfile
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PY=sys.executable
res={}
def run(key,code):
    d=f"{R}/run/{key}"; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
    open(d+"/lab.py","w").write(code)
    p=subprocess.run([PY,"lab.py"],cwd=d,capture_output=True,text=True,timeout=300,env={**os.environ,"MPLBACKEND":"Agg"})
    res[key]={"rc":p.returncode,"out":p.stdout,"err":p.stderr[-1500:]}
    print(key,p.returncode,"fig" if os.path.exists(d+"/fig.svg") else "", "wav" if os.path.exists(d+"/out.wav") else "")
    print(p.stdout if p.returncode==0 else p.stderr[-1500:])
n=0
for f in sorted(glob.glob(R+"/data/p*.txt")):
    for ch in open(f).read().split("=CH|")[1:]:
        n+=1; run(f"ch{n:02d}",re.search(r"\n```\n(.*?)\n```\n",ch,re.S).group(1))
for f in sorted(glob.glob(R+"/data/c*.py")):
    ns={}; exec(open(f).read(),ns); run(f"cap{ns['CAP']['n']:02d}",ns["CAP"]["code"])
ns={}; exec(open(R+"/data/order.py").read(),ns)
for k,v in ns["CP"].items(): run("cp"+k,v["code"])
ws={}; exec(open(R+"/data/ws.py").read(),ws)
for i,m in enumerate(ws["M"],1): run(f"ws{i:02d}",ws["HEAD"]+m["fig"]+'\nplt.tight_layout(); plt.savefig("fig.svg")\n')
json.dump(res,open(R+"/run/results.json","w"))
bad=[k for k,v in res.items() if v["rc"]]
print("failed:",bad)
sys.exit(1 if bad else 0)
