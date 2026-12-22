#!/usr/bin/env python3
"""Controleert today.json. Alleen publiceren als hier OK staat."""
import json,sys,re
from datetime import datetime,timezone
LG={"nl","en","fr","de","es"};E=[]
def ok(c,m):
    if not c:E.append(m)
def txt(o,n,mx=330):
    if not isinstance(o,dict) or set(o)!=LG:ok(False,n+": moet precies nl, en, fr, de, es hebben");return
    for k,v in o.items():ok(isinstance(v,str) and 3<=len(v)<=mx and not re.search(r"[<>]|https?:",v),f"{n}.{k}: leeg, te lang (max {mx}) of met HTML/link")
def when(s,n):
    try:
        t=datetime.fromisoformat(s);ok(t.tzinfo is not None,n+": tijdzone ontbreekt (+01:00 of +02:00)");return t
    except Exception:ok(False,n+": geen geldige tijd")
d=json.load(open(sys.argv[1] if len(sys.argv)>1 else "today.json",encoding="utf-8"))
ok(d.get("v")==1,"v moet 1 zijn");t=when(d.get("at",""),"at")
if t and t.tzinfo:
    m=(datetime.now(timezone.utc)-t).total_seconds()/60;ok(-5<=m<=120,"at moet de tijd van nu zijn")
ok(d.get("bias") in("bear","bull","neu"),"bias");ok(isinstance(d.get("price"),(int,float)) and 500<d["price"]<20000,"price");ok(isinstance(d.get("chg"),(int,float)) and abs(d["chg"])<20,"chg (procent)")
D=d.get("drivers",[]);ok(4<=len(D)<=8,"4 tot 8 drivers");ok(len({x.get("k") for x in D})==len(D),"dubbele driver")
for x in D:
    ok(x.get("k") in("fed","cpi","dxy","y10","eco","jobs","cb","geo"),"driver k");ok(x.get("t") in("bear","bull","neu"),"driver t");ok(isinstance(x.get("v"),str) and 0<len(x["v"])<=16,f"driver {x.get('k')} v");txt(x.get("w"),"driver "+str(x.get("k")),200)
N=d.get("news",[]);ok(1<=len(N)<=3,"1 tot 3 news");[txt(x,f"news {i}",240) for i,x in enumerate(N)]
txt(d.get("watch"),"watch");txt(d.get("lesson"),"lesson",240);r=d.get("dir") or {};txt(r.get("w"),"dir.w");[txt(r.get(k),"dir."+k,240) for k in("dn","up","wt")]
V=d.get("levels",[]);ok(3<=len(V)<=6,"3 tot 6 levels")
for x in V:
    p=x.get("p",0);ok(x.get("k") in("r","s"),"level k");ok((p>d["price"])==(x.get("k")=="r"),f"level {p}: r hoort boven de prijs, s eronder");txt(x.get("w"),f"level {p}",90)
C=d.get("cal",[]);ok(2<=len(C)<=8,"2 tot 8 cal")
for x in C:when(x.get("at",""),"cal at");ok(x.get("i") in("h","m","l"),"cal i");txt(x.get("n"),"cal n",90)
S=d.get("src",[]);ok(len(S)>=2 and all(str(x.get("u","")).startswith("https://") and x.get("n") for x in S),"minstens 2 bronnen met https-link")
print("\n".join(E) if E else "OK");sys.exit(bool(E))
