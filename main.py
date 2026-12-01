import json,os,urllib.request as R
V=os.environ.get("MAKEFUN_ENV_URL") or exit(1)
def post(p,b):
 return json.load(R.urlopen(R.Request(V+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})))
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)];F=[]
for q in range(32):
 r=q>>2;f=q%4*2+r%2;F.append(f)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[q][d]=x*4+y//2
  x=r+2*a;y=f+2*b
  if 0<=x<8 and 0<=y<8:J[q][d]=x*4+y//2
W=(4026531840,15);A=(0,0,2,4,7,11,16,0);M=[];N=[]
for q in range(32):
 r=q>>2;f=F[q];v=A[r]+3*(1<r<6 and 1<f<6)-(f%7==0)+(r==0)*(8*(f in(2,6))+4*(f==4))
 M.append(v);N.append(3*(min(f,7-f)+min(r,7-r))-6)
G=100000
def jp(f,s,g,d,o,t,a,z,y):
 n=0
 for e in d:
  l=J[s][e]
  if l<0 or o>>l&1:continue
  m=S[s][e]
  if not t>>m&1:continue
  n=1;u=1<<m;v=a|u
  if not g and W[y]>>l&1:z.append((f,l,v))
  else:jp(f,l,g,d,o&~u,t&~u,v,z,y)
 if not n and a:z.append((f,s,a))
def gn(b,w,k,y):
 s=b if y==0 else w;t=w if y==0 else b;o=b|w;z=[];m=s
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;g=k>>q&1
  jp(q,q,g,(0,1,2,3) if g else (0,1) if y==0 else (2,3),o^l,t,0,z,y)
 if z:return z
 m=s
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;g=k>>q&1
  for e in (0,1,2,3) if g else (0,1) if y==0 else (2,3):
   v=S[q][e]
   if v>=0 and not o>>v&1:z.append((q,v,0))
 return z
def mv(b,w,k,y,f,t,a):
 if y==0:b=b^1<<f|1<<t;w&=~a
 else:w=w^1<<f|1<<t;b&=~a
 k&=~a
 if k>>f&1:k^=1<<f|1<<t
 elif W[y]>>t&1:k|=1<<t
 return b,w,k,1-y
def ev(b,w,k,y):
 m=0;p=0;v=b
 while v:
  l=v&-v;q=l.bit_length()-1;v^=l
  if k>>q&1:m+=130;p+=N[q]
  else:m+=100;p+=M[q]
 v=w
 while v:
  l=v&-v;q=l.bit_length()-1;v^=l
  if k>>q&1:m-=130;p-=N[31-q]
  else:m-=100;p-=M[31-q]
 n=b.bit_count()+w.bit_count();t=m*(24-n);t=t//96 if t>=0 else -(-t//96)
 return (m+p+t) if y==0 else -(m+p+t)
T={};K={};H={};ND=[0];AB=[0]
def sr(b,w,k,y,q,d,a,e,p):
 ND[0]+=1
 if ND[0]>=20000:AB[0]=1;return 0
 if q>=40:return 0
 v=gn(b,w,k,y)
 if not v:return -G+p
 if p>=128 or d<=0 and not v[0][2]:return ev(b,w,k,y)
 if d<0:d=0
 z=b|w<<32|k<<64|y<<96|q<<97;t=T.get(z);m=None
 if t:
  m=t[3]
  if t[0]>=d:
   s=t[1]
   if t[2]==1:return s
   if t[2]==2 and s>=e:return s
   if t[2]==3 and s<=a:return s
 o=[]
 for x in v:
  f,n2,g=x
  if m and x==m:s=1<<30
  elif g:s=(1<<29)+g.bit_count()*16+(g&k).bit_count()*8+(W[y]>>n2&1)
  elif W[y]>>n2&1:s=1<<28
  elif (f,n2) in K.get(p,()):s=1<<27
  else:s=H.get((y,f,n2),0)
  o.append((-s,x))
 o.sort();a0=a;B=-G-1;R=o[0][1]
 for _,x in o:
  f,n2,g=x
  B2,w2,k2,y2=mv(b,w,k,y,f,n2,g)
  s=-sr(B2,w2,k2,y2,0 if g else q+1,d-1,-e,-a,p+1)
  if AB[0]:return 0
  if s>B:B=s;R=x
  if s>a:a=s
  if a>=e:
   if not g and not W[y]>>n2&1:
    K.setdefault(p,set()).add((f,n2));H[(y,f,n2)]=H.get((y,f,n2),0)+d*d+1
   break
 if abs(B)<G-200:T[z]=(d,B,3 if B<=a0 else 2 if B>=e else 1,R)
 return B
def ch(b,w,k,y,q,r):
 if len(r)==1:return r[0]
 ND[0]=0;AB[0]=0;o=list(r);B=o[0]
 for d in range(1,21):
  AB[0]=0;a=-G-1;s2=[]
  for x in o:
   f,n2,g,hh=x
   B2,w2,k2,y2=mv(b,w,k,y,f,n2,g)
   s=-sr(B2,w2,k2,y2,0 if g else q+1,d-1,-G-1,-a,1)
   if AB[0]:break
   s2.append((s,x))
   if s>a:a=s
  else:
   s2.sort(key=lambda i:-i[0]);o=[x for _,x in s2];B=o[0]
   if s2[0][0]>=G-128:break
   continue
  break
 return B
def qi(n):return (int(n[1])-1)*4+(ord(n[0])-97)//2
def qn(s):return chr(97+F[s])+str(s//4+1)
def pp(p):
 a=p.split();b=w=k=0
 for i,h in enumerate(a[0]):
  if h=='b':b|=1<<i
  elif h=='B':b|=1<<i;k|=1<<i
  elif h=='w':w|=1<<i
  elif h=='W':w|=1<<i;k|=1<<i
 return b,w,k,0 if a[1]=='b' else 1,int(a[2])
def pm(m):
 p=[qi(m[i:i+2]) for i in range(0,len(m),2)];a=0
 for x,y in zip(p,p[1:]):
  if abs(x//4-y//4)==2:
   r=(x//4+y//4)//2;f=(F[x]+F[y])//2;a|=1<<(r*4+f//2)
 return (p[0],p[-1],a,tuple(p))
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,w,k,y,q=pp(g["position"])
  x=ch(b,w,k,y,q,[pm(m) for m in g["legal_moves"]])
  g=post("/move",{"game":g["game"],"move":"".join(qn(s) for s in x[3])})
