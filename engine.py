M={'b':1,'B':2,'w':3,'W':4,'.':0}
I=[];L=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);a=[];b=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  x=r+dr;u=f+df;c=r+2*dr;d=f+2*df
  a.append(x*4+(u-(x&1))//2 if 0<=x<8 and 0<=u<8 else -1)
  b.append(c*4+(d-(c&1))//2 if 0<=c<8 and 0<=d<8 else -1)
 I.append(a);L.append(b)
N='abcdefgh'
def X(s):f=ord(s[0])-97;r=int(s[1])-1;return r*4+(f-(r&1))//2
V=(3,3,7,12,18,25,33,0);C=(0,1,3,3,3,3,1,0)
P=[V[i//4]+C[(i%4)*2+(i//4&1)] for i in range(32)]
K=[max(0,6-int(abs((i%4)*2+(i//4&1)-3.5)+abs(i//4-3.5))) for i in range(32)]
T=[0]*160
for i in range(32):
 T[32+i]=100+P[i];T[64+i]=175+K[i];T[96+i]=-100-P[31-i];T[128+i]=-175-K[i]
def E(b):
 s=m=n=0
 for i,p in enumerate(b):
  if p:s+=T[p*32+i];n+=1;m+=(100,175,-100,-175)[p-1]
 return s+(m*(26-n)//96 if m else 0)
def J(b,i,p,w,e,a,c):
 r=0
 for k in w:
  m=I[i][k];l=L[i][k]
  if m>=0 and l>=0 and not b[l] and (b[m]==e or b[m]==e+1):
   q=b[m];b[m]=0;b[l]=p;b[i]=0
   a.append(l)
   if(p&1 and((p==1 and l>=28)or(p==3 and l<4)))or not J(b,l,p,w,e,a,c):c.append(tuple(a))
   a.pop()
   r=1;b[i]=p;b[l]=0;b[m]=q
 return r
def G(b,s,co=0):
 e=4-s;c=[];q=[]
 for i,p in enumerate(b):
  if p and (p==s or p==s+1):
   w=(0,1,2,3) if p==s+1 else(0,1) if s==1 else(2,3)
   a=[i]
   J(b,i,p,w,e,a,c)
   if not co and not c:
    for k in w:
     x=I[i][k]
     if x>=0 and not b[x]:q.append((i,x))
 if c:return c
 return q if not co else []
def D(a,c):x=a//4;y=c//4;z=(x+y)//2;w=(a%4)+(c%4)+((x&1)+(y&1))//2;return z*4+(w-(z&1))//2
def Y(b,m):
 n=b[:];p=n[m[0]];n[m[0]]=0
 for a,c in zip(m,m[1:]):
  if abs(a//4-c//4)==2:n[D(a,c)]=0
 t=m[-1]
 if p==1 and t>=28:p=2
 elif p==3 and t<4:p=4
 n[t]=p;return n
n=0;B=10000;U={};KI={};HI=[[0]*32 for _ in range(32)]
class A(Exception):...
F=100000
def Q(b,s,a,z,pl):
 global n;n+=1
 if n>B:raise A
 v=E(b)
 if s==3:v=-v
 if v>=z:return z
 if v>a:a=v
 if pl>32:return a
 ms=G(b,s,1)
 if not ms:return a
 ms.sort(key=lambda m:-len(m))
 for m in ms:
  v=-Q(Y(b,m),4-s,-z,-a,pl+1)
  if v>a:a=v
  if a>=z:return z
 return a
def R(b,s,d,a,z,pl):
 global n;n+=1
 if n>B:raise A
 if d<=0:return Q(b,s,a,z,pl)
 k=(bytes(b),s);t=U.get(k);tm=None
 if t:
  if t[0]>=d:
   if t[1]==0:return t[2]
   if t[1]==1:a=max(a,t[2])
   elif t[1]==2:z=min(z,t[2])
   if a>=z:return t[2]
  tm=t[3]
 ms=G(b,s)
 if not ms:return -9000+pl
 a0=a;w=-F;bm=ms[0];kl=KI.get(pl,());e=4-s
 def o(m):return 1000000 if m==tm else HI[m[0]][m[-1]]+(10000+300*(len(m)-1) if abs(m[0]//4-m[1]//4)==2 else 4000 if m in kl else 0)
 ms.sort(key=o,reverse=True)
 for j,m in enumerate(ms):
  cq=abs(m[0]//4-m[1]//4)==2
  if j==0:v=-R(Y(b,m),e,d-1,-z,-a,pl+1)
  else:
   r=d-1
   if d>=3 and j>=3 and not cq:r=d-2
   v=-R(Y(b,m),e,r,-a-1,-a,pl+1)
   if v>a and r<d-1:v=-R(Y(b,m),e,d-1,-a-1,-a,pl+1)
   if v>a and v<z:v=-R(Y(b,m),e,d-1,-z,-a,pl+1)
  if v>w:w=v;bm=m
  if v>a:
   a=v
   if not cq:
    kl=KI.setdefault(pl,[])
    if m not in kl:kl.insert(0,m);del kl[2:]
    HI[m[0]][m[-1]]+=d*d
  if a>=z:break
 U[k]=(d,1 if a>=z else 0 if w>a0 else 2,w,bm)
 if len(U)>400000:U.clear()
 return w
def choose(po,lg):
 global n
 n=0
 if len(lg)==1:return lg[0]
 f=po.split();b=[M[c] for c in f[0]];s=3-2*(f[1]=='b')
 ms=[tuple(X(m[i:i+2]) for i in range(0,len(m),2)) for m in lg]
 ms.sort(key=lambda m:-len(m))
 bt=ms[0]
 for d in range(1,13):
  try:
   a=-F;z=F;bv=-F;bm=ms[0]
   for j,m in enumerate(ms):
    if j==0:v=-R(Y(b,m),4-s,d-1,-z,-a,1)
    else:
     v=-R(Y(b,m),4-s,d-1,-a-1,-a,1)
     if v>a and v<z:v=-R(Y(b,m),4-s,d-1,-z,-a,1)
    if v>bv:bv=v;bm=m
    if v>a:a=v
   bt=bm;ms.remove(bm);ms.insert(0,bm)
   if bv>8000:break
  except A:break
 return ''.join(N[(i%4)*2+(i//4&1)]+str(i//4+1) for i in bt)
