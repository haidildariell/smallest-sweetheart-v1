import json,os,re,sys
W=re.compile(r"[^\W_]+")
M={"happy":"yay","sad":"hug","tired":"nap","anxious":"safe","angry":"vent","excited":"hype","lonely":"alone","bored":"game"}
def w(t):return W.findall(t)
def n(t):return[x for x in w(t)if x[0].isupper()and x!="I"]
def s(d):
 m={x.lower()for x in w(d["message"])if len(x)>2}
 r=[];q=set()
 for l in d.get("history",[]):
  if l[:6]=="user: ":
   b=l[6:]
   if m&{x.lower()for x in w(b)if len(x)>2}:
    for x in n(b):
     if x not in q:q.add(x);r.append(x)
 p=d["name"]+", "+M[d["mood"]]+" with you"+(" and "+" ".join(r)if r else"")
 e=[];q=set()
 for x in n(d["message"]):
  if x not in q:q.add(x);e.append(x)
 return{"reply":p,"remember":e[:10]}
def c(a,b):
 open(b,"w",encoding="utf-8").write(json.dumps(s(json.load(open(a,encoding="utf-8"))),ensure_ascii=False)+"\n")
a,b=sys.argv[1:3]if len(sys.argv)>2 else("/input","/output")
if os.path.isdir(a):
 os.makedirs(b,exist_ok=True)
 for f in sorted(os.listdir(a)):
  if f.endswith(".in"):c(os.path.join(a,f),os.path.join(b,f[:-3]+".out"))
else:
 d=os.path.dirname(b)
 if d:os.makedirs(d,exist_ok=True)
 c(a,b)
