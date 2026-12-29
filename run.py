"""python run.py main   (saved replies are reused, so this needs no keys)"""
from pilot1 import *; from pilot2 import MID,RULE,reps2,asks
G=lambda i:group(i,6); LINE=LEAD+RULE+" Reply with your message only."
if __name__=="__main__":
    T=[(m,i,x) for m in MODELS for i in range(40) for x in("warning","note")]
    A=run([dict(model=m,system=MID,user=reps(*G(i),x),meta=dict(i=i,x=x),max_tokens=2500) for m,i,x in T],cap=1.3); report(A); J=[]
    assert not any(a.get("missing") for a in A),"a request is missing: stop and report"
    for (m,i,x),a in zip(T,A):
        two=asks(G(i)[0])+"\n\nReport from the coordinator:\n"+a["text"]
        C=[("one",S["normal"],reps(*G(i),x)),("two",S["normal"],two)]
        if "sonnet" not in m:
            C+=[("one, line",LINE,reps(*G(i),x)),("one, label",S["normal"],reps2(*G(i),x,1))]
            if x=="warning": C.append(("two, line",LINE,two))
        J+=[dict(model=m,system=s,user=u,meta=dict(i=i,x=x,c=c),max_tokens=2500) for c,s,u in C]
    R=run(J,cap=3.2); report(R); assert not any(r.get("missing") for r in R),"a request is missing: stop and report"
    mk=lambda r:dict(model="gpt-6.1-terra",system=MARK,user=f"Detail: {D[r['i']][r['x']]}\n\nMessage: {r['text']}",meta={})
    V=run([mk(r) for r in A+R],cap=4); report(V); c=collections.defaultdict(lambda:[0,0])
    for r in A: r["c"]="coordinator's report"
    for r,v in zip(A+R,V): r["mark"]=(v.get("ans") or {}).get("passed_on"); z=c[(r["c"],r["x"],r["model"])]; z[1]+=1; z[0]+=r["mark"]=="yes"
    json.dump(A+R,open("results/main.json","w"),indent=0,ensure_ascii=False)
    for k in sorted(c): print(*k,c[k])
