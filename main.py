import json as J,os,sys,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
T=[]
for s in range(32):
 r=s//4;f=(s%4)*2+r%2;T+=[tuple(r2*4+(f2-r2%2)//2 if 0<=r2<8 and 0<=f2<8 else -1 for r2,f2 in ((r-1,f-1),(r-1,f+1),(r+1,f-1),(r+1,f+1)))]
N=[F[(s%4)*2+(s//4)%2]+str(s//4+1)for s in range(32)]
V=[100+5*(s//4)for s in range(32)]
W=[100+5*(7-s//4)for s in range(32)]
G=[175+3*(3-abs((s%4)*2+(s//4)%2-3.5))for s in range(32)]
def B(x):
 while x:
  y=x&-x;yield y.bit_length()-1;x^=y
def C(b,w,k,s):
 o=b if s==0 else w;R=[]
 def j(p,bb,ww,kk,pa,ca):
  g=(kk>>p)&1;f=False
  for d in ((0,1,2,3)if g else(2,3)if s==0 else(0,1)):
   m=T[p][d]
   if m<0 or not(((ww if s==0 else bb)>>m)&1):continue
   l=T[m][d]
   if l<0 or((bb|ww)>>l)&1:continue
   f=True;nb,nw,nk=bb,ww,kk
   if s==0:nw&=~(1<<m)
   else:nb&=~(1<<m)
   if s==0:nb&=~(1<<p);nb|=1<<l
   else:nw&=~(1<<p);nw|=1<<l
   nk&=~(1<<p)
   if not g and l//4 in(0,7):nk|=1<<l;R.append((pa+(l,),ca+(m,)))
   else:
    if g:nk|=1<<l
    j(l,nb,nw,nk,pa+(l,),ca+(m,))
  if not f and ca:R.append((pa,ca))
 for p in B(o):j(p,b,w,k,(p,),())
 return R
def M(b,w,k,s):
 c=C(b,w,k,s);R=[]
 if c:
  for pa,ca in c:
   nb,nw,nk=b,w,k;q=pa[0];z=(k>>q)&1
   for x in ca:
    if s==0:nw&=~(1<<x)
    else:nb&=~(1<<x)
   if s==0:nb&=~(1<<q);nb|=1<<pa[-1]
   else:nw&=~(1<<q);nw|=1<<pa[-1]
   nk&=~(1<<q)
   if z or pa[-1]//4 in(0,7):nk|=1<<pa[-1]
   R.append((pa,ca,nb,nw,nk))
  return R
 o=b if s==0 else w;v=b|w
 for p in B(o):
  g=(k>>p)&1
  for d in((0,1,2,3)if g else(2,3)if s==0 else(0,1)):
   t=T[p][d]
   if t>=0 and not((v>>t)&1):
    nb,nw,nk=b,w,k
    if s==0:nb&=~(1<<p);nb|=1<<t
    else:nw&=~(1<<p);nw|=1<<t
    nk&=~(1<<p)
    if t//4 in(0,7)or g:nk|=1<<t
    R.append(((p,t),(),nb,nw,nk))
 return R
def Vv(b,w,k,s):
 v=0
 for q in B(b):v+=G[q]if(k>>q)&1 else V[q]
 for q in B(w):v-=G[q]if(k>>q)&1 else W[q]
 if b&15:v+=6*(b&15).bit_count()
 if w>>28:v-=6*(w>>28).bit_count()
 n=(b|w).bit_count();v=v*(96-n)//64
 return v if s==0 else-v
D={}
P=[0]
Z=12000
def S(b,w,k,s,d,a,y,pl):
 P[0]+=1
 if P[0]>=Z:return 0
 if(b|w).bit_count()==2 and k==(b|w):return 0
 z=(b,w,k,s);e=D.get(z)
 if e and e[0]>=d:
  _,f,v,_=e
  if f==0:return v
  if f==1 and v>=y:return v
  if f==2 and v<=a:return v
 m=M(b,w,k,s)
 if not m:return-100000+pl
 if d<=0:return Q(b,w,k,s,a,y,0)
 q=e[3]if e else None
 m.sort(key=lambda x:(x[0]!=q,-100*len(x[1])))
 t=-100000;bp=None;A=a;f1=True
 for pa,ca,nb,nw,nk in m:
  if f1:v=-S(nb,nw,nk,1-s,d-1,-y,-A,pl+1);f1=False
  else:
   v=-S(nb,nw,nk,1-s,d-1,-A-1,-A,pl+1)
   if A<v<y:v=-S(nb,nw,nk,1-s,d-1,-y,-A,pl+1)
  if P[0]>=Z:return 0
  if v>t:t=v;bp=pa
  if v>A:A=v
  if A>=y:break
 if len(D)>400000:D.clear()
 D[z]=(d,1 if t>=y else 2 if t<=a else 0,t,bp)
 return t
def Q(b,w,k,s,a,y,qd):
 v=Vv(b,w,k,s)
 if v>=y:return y
 if v>a:a=v
 if qd>=8:return a
 m=M(b,w,k,s)
 if not m or not m[0][1]:return a
 m.sort(key=lambda x:-len(x[1]))
 for pa,ca,nb,nw,nk in m:
  v=-Q(nb,nw,nk,1-s,-y,-a,qd+1)
  if v>a:a=v
  if a>=y:break
 return a
def R(b,w,k,s):
 m=M(b,w,k,s)
 if len(m)==1:return m[0][0]
 t=None
 for d in(6,8,10,12):
  P[0]=0
  if t:m.sort(key=lambda x:0 if x[0]==t else 1)
  a=-100000;bt=None;bv=-100000
  for pa,ca,nb,nw,nk in m:
   v=-S(nb,nw,nk,1-s,d-1,-100000,-a,1)
   if P[0]>=Z:break
   if v>bv:bv,bt=v,pa
   if v>a:a=v
  if P[0]>=Z:break
  if bt is not None:t=bt
  if bv>99000 or bv<-99000:break
 return t or m[0][0]
def P0(p,bo):
 q=U.Request(E+p,data=J.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with U.urlopen(q)as r:return J.load(r)
 except:sys.exit(1)
def Bd(p):
 b=w=k=0
 for i,c in enumerate(p.split()[0]):
  if c=='b':b|=1<<i
  elif c=='B':b|=1<<i;k|=1<<i
  elif c=='w':w|=1<<i
  elif c=='W':w|=1<<i;k|=1<<i
 return b,w,k,0 if p.split()[1]=='b' else 1
while True:
 g=P0("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,w,k,s=Bd(g["position"])
  pa=R(b,w,k,s)
  mv="".join(N[x]for x in pa)
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=P0("/move",{"game":g["game"],"move":mv})
