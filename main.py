import os,json,urllib.request as q
R=[i//4 for i in range(32)]
F=[2*(i%4)+(i//4)%2 for i in range(32)]
N=['%c%d'%(97+F[i],R[i]+1) for i in range(32)]
D=[(1,1),(1,-1),(-1,1),(-1,-1)]
S=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
M=[[-1]*32 for _ in range(32)]
for i in range(32):
 for d,(dr,df) in enumerate(D):
  r,f=R[i]+dr,F[i]+df
  if 0<=r<8 and 0<=f<8 and (r+f)%2==0:
   S[i][d]=r*4+(f-(r&1))//2
   r2,f2=r+dr,f+df
   if 0<=r2<8 and 0<=f2<8:
    J[i][d]=r2*4+(f2-(r2&1))//2;M[i][J[i][d]]=S[i][d]
PM=[0,4,9,15,22,30,40,55]
VL=[0]*160
for _p in (-2,-1,1,2):
 for _i in range(32):
  if _p*_p==1:_v=100+(PM[R[_i]] if _p>0 else PM[7-R[_i]])
  else:_v=200+7-abs(2*R[_i]-7)-abs(2*F[_i]-7)
  VL[(_p+2)*32+_i]=_v if _p>0 else -_v
TT={}
KL={}
ND=[0]
BG=[25000]
class BO(Exception):pass
def ev(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p:n+=1;s+=VL[(p+2)*32+i]
 if n<=10:s+=s//6
 return s
def jumps(b,i,s,pa,out,ds):
 h=0
 for d in ds:
  o=S[i][d];l=J[i][d]
  if o>=0 and l>=0 and b[o]*s<0 and b[l]==0:
   h=1;p=b[i];v=b[o];b[l]=p;b[i]=0;b[o]=0
   if (p>0 and R[l]==7) or (p<0 and R[l]==0):
    b[l]=2 if p>0 else -2;out.append(pa+[l])
   else:jumps(b,l,s,pa+[l],out,ds)
   b[i]=p;b[o]=v;b[l]=0
 if not h and len(pa)>1:out.append(pa)
def gen(b,s):
 cp=[];qu=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  ds=range(4) if p*p==4 else range(2) if s==1 else range(2,4)
  n=len(cp);jumps(b,i,s,[i],cp,ds)
  if len(cp)==n:
   for d in ds:
    t=S[i][d]
    if t>=0 and b[t]==0:qu.append([i,t])
 return cp if cp else qu
def do(b,m):
 o=b[m[0]];b[m[0]]=0;c=[]
 for a,z in zip(m,m[1:]):
  k=M[a][z];c.append((k,b[k]));b[k]=0
 p=o
 if (o>0 and R[m[-1]]==7) or (o<0 and R[m[-1]]==0):p=2 if o>0 else -2
 b[m[-1]]=p
 return o,c
def un(b,m,w):
 o,c=w;b[m[-1]]=0
 for k,v in c:b[k]=v
 b[m[0]]=o
def ord(ms,b,s,pl):
 tm=TT.get((tuple(b),s));o=[]
 if tm in ms:ms.remove(tm);o.append(tm)
 kl=KL.get(pl,[]);cp=[];qu=[]
 for m in ms:
  if abs(R[m[0]]-R[m[-1]])>1:cp.append(m)
  elif m in kl:qu.insert(0,m)
  else:qu.append(m)
 return o+cp+qu
def qs(b,s,a,be,pl):
 ND[0]+=1
 if ND[0]>BG[0]:raise BO
 ms=gen(b,s)
 cp=[m for m in ms if abs(R[m[0]]-R[m[-1]])>1]
 if not cp:return ev(b)*s
 for m in ord(cp,b,s,pl):
  w=do(b,m);v=-qs(b,-s,-be,-a,pl+1);un(b,m,w)
  if v>=be:return be
  if v>a:a=v
 return a
def sr(b,s,d,a,be,pl):
 ND[0]+=1
 if ND[0]>BG[0]:raise BO
 if d<=0:return qs(b,s,a,be,pl)
 ms=gen(b,s)
 if not ms:return pl-10000
 for m in ord(ms,b,s,pl):
  w=do(b,m);v=-sr(b,-s,d-1,-be,-a,pl+1);un(b,m,w)
  if v>=be:
   if abs(R[m[0]]-R[m[-1]])<=1:
    kl=KL.setdefault(pl,[])
    if m not in kl:kl.insert(0,m);del kl[2:]
   return be
  if v>a:a=v
 return a
def rt(b,s,d):
 ms=gen(b,s);a=-99999;bm=ms[0]
 for m in ord(ms,b,s,0):
  w=do(b,m);v=-sr(b,-s,d-1,-99999,-a,1);un(b,m,w)
  if v>a:a=v;bm=m
 TT[(tuple(b),s)]=bm
 return bm
def th(b,s):
 n=sum(1 for p in b if p)
 BG[0]=45000 if n<=8 else 25000
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 ND[0]=0;bm=ms[0];d=1
 while d<40:
  try:bm=rt(b,s,d)
  except BO:break
  d+=1
 return bm
E=os.environ.get('MAKEFUN_ENV_URL','')
def post(u,o):
 r=q.Request(E+u,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 with q.urlopen(r) as x:return json.load(x)
V={'b':1,'B':2,'w':-1,'W':-2}
while True:
 g=post('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  t=g['position'].split();b=[V.get(c,0) for c in t[0]];s=1 if t[1]=='b' else -1
  m=th(b,s);mv=''.join(N[i] for i in m)
  lm=g.get('legal_moves') or []
  if lm and mv not in lm:mv=lm[0]
  g=post('/move',{'game':g['game'],'move':mv})
