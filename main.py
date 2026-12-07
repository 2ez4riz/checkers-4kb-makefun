import json,os,sys,urllib.request as r
M=10**5
def Z():
 s=[-1]*128;j=s[:]
 for q in range(32):
  a=q>>2;b=q%4*2+(a&1)
  for d in range(4):
   e=1 if d<2 else-1;f=1 if d%2 else-1
   u,v=a+e,b+f
   if-1<u<8 and-1<v<8:s[q*4+d]=u*4+(v>>1)
   w,x=u+e,v+f
   if-1<w<8 and-1<x<8:j[q*4+d]=w*4+(x>>1)
 return s,j
ST,JU=Z()
Q=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
G=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
def j(f,q,g,a,b,c,o,t,k,p,z):
 y=0
 for d in range(a,b):
  h=ST[q*4+d];l=JU[q*4+d]
  if l<0 or o>>l&1 or not t>>h&1:continue
  y=1;w=1<<h;u=k|w
  if not g and l>>2==c:z.append((f,l,u,1,p+(l,)))
  else:j(f,l,g,a,b,c,o&~w,t&~w,u,p+(l,),z)
 if not y and k:z.append((f,q,k,0,p))
def n(B,W,k,s):
 u,t,a,b=(W,B,2,3)if s else(B,W,0,1)
 c=7-7*s;o=B|W;z=[];w=[]
 p=u
 while p:
  h=p&-p;p^=h;q=h.bit_length()-1
  g=k>>q&1;f,l=(0,3)if g else(a,b)
  j(q,q,g,f,l+1,c,o^(1<<q),t,0,(q,),z)
  for d in range(f,l+1):
   v=ST[q*4+d]
   if v>=0 and not o>>v&1:w.append((q,v,0,not g and v>>2==c,(q,v)))
 return z or w
def ap(B,W,k,s,m):
 f,t,c,r,_=m;g=k>>f&1;k&=~(1<<f);k&=~c
 x=[B,W];x[s]&=~(1<<f);x[1-s]&=~c;x[s]|=1<<t;B,W=x
 if r or g:k|=1<<t
 return B,W,k,s^1
def d(s):
 p=s.split();v=p[1]=="w"
 q=int((p[2:]+["0"])[0]);B=W=k=0
 for i,ch in enumerate(p[0]):
  b=1<<i
  B|=(ch in"bB")*b;W|=(ch in"wW")*b;k|=(ch in"BW")*b
 return B,W,k,v,q
def v(x,r,k):
 m=0;o=0
 for q in range(32):
  if x>>q&1:
   g=k>>q&1;m+=100+30*g;o+=G[q]if g else Q[q^31*r]
 return m,o
def ev(B,W,k,s):
 m,o=v(B,0,k);n,p=v(W,1,k);m-=n;o-=p
 t=(B|W).bit_count();u=m*(24-t)
 u=int(u/96)
 y=m+o+u
 return y*(1-2*s)
def tb(s,y,z):
 if s>=M-128:return s+z*y
 if s<=-M+128:return s-z*y
 return s
T={};H=[0]*2048
def E(m,x):
 return x is not None and m[:3]==x[:3]
def O(v,t,y,s,k):
 l=Y[y];z=[]
 for m in v:
  f,o,c,r,_=m
  if E(m,t):w=600000
  elif c:w=500000+100*c.bit_count()+30*(c&k).bit_count()+(50 if r else 0)
  elif r:w=400000
  elif E(m,l[0]):w=300001
  elif E(m,l[1]):w=300000
  else:w=min(H[s<<10|f<<5|o],299999)
  z.append((w,m))
 z.sort(key=lambda x:-x[0])
 return[m for _,m in z]
def X(B,W,k,s,d,a,b,y,q,g):
 global N,A
 N+=1
 if L and N>=L:A=1;return 0
 if q>=40:return 0
 v=n(B,W,k,s)
 if not v:return-M+y
 if g>=400:return 0
 if y>=128 or(d<=0 and not v[0][2]):return ev(B,W,k,s)
 d*=d>0
 p=400-g if g>272 else 0
 z=(B,W,k,s,q,p)
 f=T.get(z);t=None
 if f:
  if f[0]>=d:
   w=tb(f[1],y,-1)
   if f[2]<2 or(f[2]==2 and w>=b)or(f[2]>2 and w<=a):return w
  t=f[3]
 v=O(v,t,y,s,k);a0=a;w2=-M;bm=v[0]
 for m in v:
  x=-X(*ap(B,W,k,s,m),d-1,-b,-a,y+1,(q+1)*(m[2]==0),g+1)
  if A:return 0
  if x>w2:w2=x;bm=m
  if x>a:a=x
  if a>=b:
   if m[2]==0 and not m[3]:
    kl=Y[y];mk=(m[0],m[1],m[2])
    if kl[0]!=mk:kl[:]=[mk,kl[0]]
    H[s<<10|m[0]<<5|m[1]]+=d*d+1
   break
 T[z]=(d,tb(w2,y,1),1+(w2<=a0)*2+(w2>=b),bm)
 return w2
def S(B,W,k,s,q,g):
 global Y,N,L,A
 Y=[[None]*2 for _ in range(130)];N=0
 o=n(B,W,k,s)
 if not o:return None
 if len(o)==1:return o[0]
 b=o[0]
 for d in range(1,65):
  L=0 if d==1 else 4000;A=0;a=-M;z=[]
  for m in o:
   x=-X(*ap(B,W,k,s,m),d-1,-M,-a,1,(q+1)*(m[2]==0),g+1)
   if A:break
   z.append((x,m));a=max(a,x)
  if A:break
  z.sort(key=lambda x:-x[0]);o=[m for _,m in z];b=o[0]
  if z[0][0]>=M-128:break
 return b
def R2(p,b):
 try:
  with r.urlopen(r.Request(EU+p,json.dumps(b).encode()))as z:return json.load(z)
 except r.HTTPError as x:return{"_err":x.code}
def h(p,l,y):
 B,W,k,s,q=d(p);v=n(B,W,k,s)
 if not v:return l[0] if l else None
 m=S(B,W,k,s,q,y)
 w="".join(chr(97+(u%4)*2+(u>>2&1))+str(u//4+1)for u in m[4])
 return w if w in l else l[0]
def f():
 global EU
 EU=os.getenv("MAKEFUN_ENV_URL")
 while True:
  g=R2("/game",{})
  if"_err"in g:sys.exit(g["_err"])
  if g["status"]=="done":break
  while g["status"]=="your_move":
   l=g["legal_moves"];m=h(g["position"],l,g.get("plies",0))
   if m is None:sys.exit(1)
   for c in dict.fromkeys([m]+l):
    g2=R2("/move",{"game":g["game"],"move":c})
    if"_err"not in g2:g=g2;break
    if g2["_err"]!=400:sys.exit(g2["_err"])
   else:sys.exit(1)
if __name__=="__main__":f()
