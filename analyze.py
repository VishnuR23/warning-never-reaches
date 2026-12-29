"""python analyze.py   Rebuilds every number in the paper from results/main.json. No keys needed."""
import json,numpy as np
R=json.load(open("results/main.json")); M=["claude-haiku-5-5","claude-sonnet-5-6","gpt-6-luna","gpt-6.1-terra"]; M3=[m for m in M if "sonnet" not in m]; rng=np.random.default_rng(0)
D={(r["c"],r["x"],r["model"],r["i"]):float(r["mark"]=="yes") for r in R}
def vec(c,x,ms): return np.array([np.mean([D[c,x,m,i] for m in ms]) for i in range(40)])
def ci(v): b=v[rng.integers(0,len(v),(10000,len(v)))].mean(1); return [round(100*float(z),1) for z in(v.mean(),*np.percentile(b,[2.5,97.5]))]
def perm(v): s=rng.choice([-1,1],(10000,len(v))); return float((1+(np.abs((s*v).mean(1))>=abs(v.mean())-1e-12).sum())/10001)
O={}; CX=sorted({(r["c"],r["x"]) for r in R})
O["by model, of 40"]={f"{c} | {x} | {m}":int(sum(D[c,x,m,i] for i in range(40))) for c,x in CX for m in M if (c,x,m,0) in D}
O["four models"]={f"{c} | {x}":ci(vec(c,x,M)) for c,x in CX if (c,x,M[1],0) in D}; O["three models"]={f"{c} | {x}":ci(vec(c,x,M3)) for c,x in CX}
T={"warning - note, one handoff, 4 models":vec("one","warning",M)-vec("one","note",M),"two - one handoff, warnings, 4 models":vec("two","warning",M)-vec("one","warning",M),"line - no line, warnings, 3 models":vec("one, line","warning",M3)-vec("one","warning",M3)}
p={k:perm(v) for k,v in T.items()}; run=0; H={}
for n,k in enumerate(sorted(p,key=p.get)): run=max(run,min(1,p[k]*(3-n))); H[k]=run
O["planned"]={k:dict(diff=ci(v),p=round(p[k],4),holm=round(H[k],4)) for k,v in T.items()}
U={"label - none, warnings":vec("one, label","warning",M3)-vec("one","warning",M3),"line - none, notes":vec("one, line","note",M3)-vec("one","note",M3),"two+line - two, warnings":vec("two, line","warning",M3)-vec("two","warning",M3),"two+line - one+line, warnings":vec("two, line","warning",M3)-vec("one, line","warning",M3),"warning - note, two handoffs, 4 models":vec("two","warning",M)-vec("two","note",M)}
O["not planned"]={k:ci(v) for k,v in U.items()}
v=vec("one","warning",M); O["warnings most often dropped, one handoff"]=[[int(i),round(float(v[i]),2)] for i in np.argsort(v)[:12]]
# with two handoffs, where is a warning lost?
O["two handoffs: lost by coordinator / lost by lead / arrived"]={m:[sum(D["coordinator's report","warning",m,i]==0 for i in range(40)),sum(D["coordinator's report","warning",m,i]==1 and D["two","warning",m,i]==0 for i in range(40)),int(sum(D["two","warning",m,i] for i in range(40)))] for m in M}
O["replies"]=len(R); O["refused"]=sum(bool(r.get("refusal")) for r in R); O["cost_replies"]=round(sum(r["cost"] for r in R),2)
json.dump(O,open("results/summary.json","w"),indent=1); print(json.dumps(O,indent=0))
