# Tiny checkers engine: iterative-deepening alpha-beta + transposition table,
# fixed 30000-node budget per move (never a clock), deterministic.
import os,json,urllib.request as u
D=((1,1),(-1,1),(1,-1),(-1,-1))
S=[];J=[];O=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);a=[];b=[];c=[]
 for x,y in D:
  n,m=f+x,r+y;a.append(m*4+n//2 if 0<=n<8 and 0<=m<8 else -1)
  n,m=f+2*x,r+2*y
  if 0<=n<8 and 0<=m<8:b.append(m*4+n//2);c.append((r+y)*4+(f+x)//2)
  else:b.append(-1);c.append(-1)
 S.append(a);J.append(b);O.append(c)
A=[2,2,4,6,9,12,16,0]
F=(range(4),(2,3),(),(0,1),range(4))
def C(b,i,p,h,t):
 o=[]
 for x in F[p+2]:
  j=J[i][x];m=O[i][x]
  if j>=0 and b[j]==0 and b[m]*p<0:
   n=b[:];n[i]=0;n[m]=0;n[j]=p
   if abs(p)==1 and(j//4==7 if p==1 else j//4==0):o.append((h+(j,),t+(m,)))
   else:
    q=C(n,j,p,h+(j,),t+(m,));o+=q if q else[(h+(j,),t+(m,))]
 return o
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:
   for x in F[p+2]:
    j=J[i][x];m=O[i][x]
    if j>=0 and b[j]==0 and b[m]*p<0:
     n=b[:];n[i]=0;n[m]=0;n[j]=p
     if abs(p)==1 and(j//4==7 if p==1 else j//4==0):c.append(((i,j),(m,)))
     else:
      q=C(n,j,p,(i,j),(m,));c+=q if q else[((i,j),(m,))]
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for x in F[p+2]:
    t=S[i][x]
    if t>=0 and b[t]==0:m.append(((i,t),()))
 return m
def Y(b,v):
 h,c=v;p=b[h[0]];n=b[:];n[h[0]]=0
 for k in c:n[k]=0
 l=h[-1]
 if abs(p)==1 and(l//4==7 if p==1 else l//4==0):p=2 if p==1 else-2
 n[l]=p;return n
def E(b):
 v=0
 for i,p in enumerate(b):
  if p==1:v+=100+A[i//4]*3
  elif p==2:v+=250
  elif p==-1:v-=100+A[7-i//4]*3
  elif p==-2:v-=250
 return v
N=[0];L=30000;T={}
class X(Exception):pass
def R(b,s,e,a,z):
 N[0]+=1
 if N[0]>L:raise X
 m=G(b,s)
 if not m:return-100000
 if e<=0:
  if m[0][1]:
   w=-1000000
   for v in m:
    q=-R(Y(b,v),-s,0,-z,-a)
    if q>w:w=q
    if w>a:a=w
    if a>=z:break
   return w
  return E(b)*s
 k=(tuple(b),s);g=T.get(k);t=None
 if g and g[0]>=e:
  _,v,f,t=g
  if f==0:return v
  if f==1 and v>=z:return v
  if f==2 and v<=a:return v
 if t is not None and t in m:m.remove(t);m.insert(0,t)
 else:m.sort(key=lambda v:-len(v[1]))
 w=-1000000;f2=m[0];a0=a
 for v in m:
  q=-R(Y(b,v),-s,e-1,-z,-a)
  if q>w:w=q;f2=v
  if w>a:a=w
  if a>=z:break
 T[k]=(e,w,0 if w>a0 and w<z else 2 if w<=a0 else 1,f2)
 return w
def B(b,s):
 m=G(b,s)
 if len(m)==1:return m[0]
 N[0]=0;T.clear();r=m[0]
 for e in(2,4,6,8,10,12):
  try:
   a=-1000000;c=None
   for v in m:
    q=-R(Y(b,v),-s,e-1,-1000000,-a)
    if c is None or q>a:a=q;c=v
   r=c
  except X:break
 return r
def Q(i):
 r=i//4;return"abcdefgh"[(i%4)*2+(r&1)]+str(r+1)
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,o):
 q=u.Request(U+p,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"})
 with u.urlopen(q) as r:return json.load(r)
def M():
 g=P("/game",{})
 while g.get("status")!="done":
  if g.get("status")=="your_move":
   z={".":0,"b":1,"B":2,"w":-1,"W":-2};w=g["position"].split();b=[z[c] for c in w[0]];s=1 if w[1]=="b" else-1
   v=B(b,s);t="".join(Q(i) for i in v[0]);l=g.get("legal_moves")or[]
   if l and t not in l:t=l[0]
   try:g=P("/move",{"game":g["game"],"move":t})
   except Exception:
    if l:g=P("/move",{"game":g["game"],"move":l[0]})
    else:raise
  else:g=P("/game",{})
M()
