import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def post(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(f"{p} {e}")
NM="a1c1e1g1b2d2f2h2a3c3e3g3b4d4f4h4a5c5e5g5b6d6f6h6a7c7e7g7b8d8f8h8"
IX={NM[i:i+2]:i//2 for i in range(0,64,2)}
MP=dict(zip("bBwW.",(1,2,-1,-2,0)))
NB=[]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1)
 NB.append([((i+4*d+(r&1)+(e-1)//2) if 0<=r+d<8 and 0<=f+e<8 else -1,(i+8*d+e) if 0<=r+2*d<8 and 0<=f+2*e<8 else -1,d) for d,e in((1,1),(1,-1),(-1,1),(-1,-1))])
class AB(Exception):pass
LIM=30000
ND=0
TT={}
KI=[[0,0] for _ in range(24)]
def ev(b):
 t=0;n=0;k=0
 for i,p in enumerate(b):
  if p:
   n+=1;r=i>>2;f=(i&3)*2+(r&1);a=abs(p)
   v=140 if a==2 else 100+(r if p>0 else 7-r)*4
   if a==2:k+=1 if p>0 else -1
   if 2<=f<=5 and 2<=r<=5:v+=6 if a==1 else 4
   t+=v if p>0 else -v
 return t+k*(24-n)*4
def caps(b,s,i,p,pa,out):
 f=False
 for st,ju,dr in NB[i]:
  if ju>=0 and b[st]*s<0 and b[ju]==0 and (abs(p)==2 or dr==s):
   q=b[st];b[st]=0;b[i]=0;b[ju]=p;r=ju>>2
   if abs(p)==1 and ((s>0 and r==7) or (s<0 and r==0)):out.append(pa+[ju]);f=True
   elif caps(b,s,ju,p,pa+[ju],out):f=True
   else:out.append(pa+[ju]);f=True
   b[st]=q;b[i]=p;b[ju]=0
 return f
def gen(b,s):
 out=[]
 for i,p in enumerate(b):
  if p*s>0:caps(b,s,i,p,[i],out)
 if out:return out
 for i,p in enumerate(b):
  if p*s>0:
   for st,ju,dr in NB[i]:
    if st>=0 and b[st]==0 and (abs(p)==2 or dr==s):out.append([i,st])
 return out
def do(b,pa,s):
 x=b[pa[0]];b[pa[0]]=0;c=[]
 for a,z in zip(pa,pa[1:]):
  if abs(z-a)>6:
   m=a+(z-a)//2+((a>>2)&1);c.append((m,b[m]));b[m]=0
 b[pa[-1]]=x;r=pa[-1]>>2
 if abs(x)==1 and ((s>0 and r==7) or (s<0 and r==0)):b[pa[-1]]=2*s;return c,1
 return c,0
def undo(b,pa,c,cr,s):
 x=b[pa[-1]];b[pa[-1]]=0
 for m,q in c:b[m]=q
 b[pa[0]]=s if cr else x
def j(p):return len(p)-1 if abs(p[1]-p[0])>6 else 0
def qs(b,s,a,be):
 global ND
 ND+=1
 if ND>LIM:raise AB
 st=ev(b)*s
 if st>=be:return be
 if st>a:a=st
 ms=gen(b,s)
 if not ms:return -9999
 if j(ms[0])==0:return a
 ms.sort(key=lambda m:-j(m))
 for m in ms:
  c,cr=do(b,m,s);v=-qs(b,-s,-be,-a);undo(b,m,c,cr,s)
  if v>a:a=v
  if a>=be:break
 return a
def ab(b,s,d,a,be,pl,nc):
 global ND
 ND+=1
 if ND>LIM:raise AB
 if d<=0:return qs(b,s,a,be)
 k=(tuple(b),s,nc);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==-1 and e[1]<=a:return e[1]
 ms=gen(b,s)
 if not ms:return -10000+pl
 bm=e[3] if e else None
 ms.sort(key=lambda m:(m!=bm,-j(m),m!=KI[pl][0] and m!=KI[pl][1]))
 ao=a;best=-10001;bestm=ms[0]
 for m in ms:
  c,cr=do(b,m,s);v=0 if not c and nc>38 else -ab(b,-s,d-1,-be,-a,pl+1,0 if c else nc+1);undo(b,m,c,cr,s)
  if v>best:best=v;bestm=m
  if best>a:a=best
  if a>=be:
   if j(m)==0:KI[pl][1]=KI[pl][0];KI[pl][0]=m
   break
 TT[k]=(d,best,-1 if best<=ao else 1 if best>=be else 0,bestm)
 if len(TT)>250000:TT.clear()
 return best
def choose(pos,legal):
 global ND
 f=pos.split();b=[MP[c] for c in f[0]];s=1 if f[1]=="b" else -1;nc=int(f[2])
 if len(legal)==1:return legal[0]
 ms=[(m,[IX[m[i:i+2]] for i in range(0,len(m),2)]) for m in legal]
 def rk(x):
  pa=x[1];c,cr=do(b,pa,s);v=ev(b)*s;undo(b,pa,c,cr,s);return (-j(pa),-v)
 ms.sort(key=rk);best=ms[0][0];ND=0
 for d in range(2,13):
  try:
   a=-10001;bv=-10001;bm=best;sc=[]
   for m,pa in ms:
    c,cr=do(b,pa,s);v=0 if not c and nc>38 else -ab(b,-s,d-1,-10001,-a,1,0 if c else nc+1);undo(b,pa,c,cr,s)
    sc.append((v,m,pa))
    if v>bv:bv=v;bm=m
    if v>a:a=v
   best=bm;sc.sort(key=lambda t:-t[0]);ms=[(m,pa) for v,m,pa in sc]
  except AB:break
 return best
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
