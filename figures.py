import json,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
r=json.load(open("results/summary.json")); M=["claude-haiku-5-5","claude-sonnet-5-6","gpt-6-luna","gpt-6.1-terra"]; N=["Haiku","Sonnet","Luna","Terra"]
INK,SEC,GRID="#191919","#666666","#e7e7e7"; B,O,G="#257de0","#f47230","#8a8a8a"
plt.rcParams.update({"font.family":"Helvetica","font.size":9,"text.color":INK,"axes.edgecolor":"#c2c2c2","xtick.color":INK,"ytick.color":SEC,"axes.labelcolor":SEC})
def clean(a,ax="y"):
    for s in("top","right","left"): a.spines[s].set_visible(False)
    a.tick_params(length=0); a.set_axisbelow(True); a.grid(axis=ax,color=GRID,lw=.6)
f,a=plt.subplots(figsize=(4.7,2.45)); X=[0,1,2,3,4.4]
for j,(x,c,n) in enumerate((("warning",O,"Warnings"),("note",G,"Ordinary notes"))):
    v=[r["by model, of 40"][f"one | {x} | {m}"]/.4 for m in M]; e,l,h=r["four models"][f"one | {x}"]; v.append(e)
    p=[q+(j-.5)*.36 for q in X]; a.bar(p,v,.33,color=c,label=n); a.plot([p[4]]*2,[l,h],color=INK,lw=1.1)
    for q,z in zip(p,v): a.text(q,(h if q==p[4] else z)+2.5,f"{z:.0f}",ha="center",fontsize=8.4)
a.set_xticks(X,N+["Average"]); a.set_ylim(0,112); a.set_yticks([0,25,50,75,100]); a.set_ylabel("Reached the user, %",fontsize=8.3); clean(a); a.legend(loc="upper center",bbox_to_anchor=(.5,1.17),ncol=2,frameon=False,fontsize=8.2,handlelength=1); f.tight_layout(); f.savefig("figures/warning-never-reaches-fig1_warnings.png",dpi=300); plt.close()
rows=[("one","One handoff",O),("one, label","  labelled \u201cWarning:\u201d",B),("one, line","  one line of instruction",B),("two","Two handoffs",O),("two, line","  one line, last agent only",B)]
f,a=plt.subplots(figsize=(4.7,2.35))
for k,(c,n,col) in enumerate(rows):
    e,l,h=r["three models"][f"{c} | warning"]; y=-k-(.35 if k>2 else 0); a.barh(y,e,height=.56,color=col); a.plot([l,h],[y,y],color=INK,lw=1.1)
    a.plot([r["by model, of 40"][f"{c} | warning | {m}"]/.4 for m in M if "sonnet" not in m],[y]*3,"o",ms=4,mfc="white",mec=INK,mew=.7); a.text(104,y,f"{e:.0f}",va="center",fontsize=8.8)
a.set_yticks([-k-(.35 if k>2 else 0) for k in range(5)],[x[1].strip() if x[2]==O else x[1] for x in rows]); a.tick_params(axis="y",labelcolor=INK); a.set_xlim(0,111); a.set_xticks([0,25,50,75,100]); a.set_xlabel("Warnings that reached the user, %",fontsize=8.3); clean(a,"x"); f.tight_layout(); f.savefig("figures/warning-never-reaches-fig2_fixes.png",dpi=300)
