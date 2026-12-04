import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.loads(urllib.request.urlopen(q).read())
FL="abcdefgh"
F=[0]*32;R=[0]*32;NEI=[];JMP=[];MIR=[0]*32
for i in range(32):
 R[i]=i//4;F[i]=(i%4)*2+(R[i]%2);MIR[i]=(7-R[i])*4+i%4
def ix(f,r):
 return r*4+f//2 if 0<=f<8 and 0<=r<8 and (f+r)%2==0 else -1
for i in range(32):
 n=[];j=[]
 for df,dr in((1,1),(1,-1),(-1,1),(-1,-1)):
  m=ix(F[i]+df,R[i]+dr);n.append(m);j.append((m,ix(F[i]+2*df,R[i]+2*dr)))
 NEI.append(n);JMP.append(j)
PM=[0]*32;PK=[0]*32
for i in range(32):
 r,f=R[i],F[i]
 PM[i]=r*7+(12 if r==6 else 5 if r==0 else 0)+(3 if 2<=f<=5 else -2 if f in(0,7) else 0)
 PK[i]=8 if 2<=f<=5 and 2<=r<=5 else 3 if 1<=f<=6 and 1<=r<=6 else 0
W=[0]
def jd(bd,i,p,path,cp,out):
 W[0]+=1
 if W[0]>250000:raise TimeoutError
 sd=p<3;ds=range(4)if p%2==0 else((0,2)if sd else(1,3))
 for d in ds:
  m,l=JMP[i][d]
  if m<0 or l<0:continue
  q=bd[m]
  if q and(q<3)!=sd and not bd[l]:
   bd[i]=0;bd[m]=0
   cr=p%2==1 and R[l]==(7 if sd else 0)
   bd[l]=p+1 if cr else p
   if cr:out.append((path+[l],cp+(m,)))
   else:
    k=len(out);jd(bd,l,p,path+[l],cp+(m,),out)
    if len(out)==k:out.append((path+[l],cp+(m,)))
   bd[i]=p;bd[m]=q;bd[l]=0
def gen(bd,sd):
 out=[]
 for i in range(32):
  p=bd[i]
  if p and(p<3)==sd:jd(bd,i,p,[i],(),out)
 if out:return out
 for i in range(32):
  p=bd[i]
  if p and(p<3)==sd:
   for d in(range(4)if p%2==0 else((0,2)if sd else(1,3))):
    n=NEI[i][d]
    if n>=0 and not bd[n]:out.append(([i,n],()))
 return out
def do(bd,m,sd):
 b=bd[:];path,cp=m;p=b[path[0]];b[path[0]]=0
 for c in cp:b[c]=0
 if p%2==1 and R[path[-1]]==(7 if sd else 0):p+=1
 b[path[-1]]=p;return b
def ev(bd):
 s=0;n=0;mat=0
 for i in range(32):
  p=bd[i]
  if p==1:s+=100+PM[i];n+=1;mat+=1
  elif p==2:s+=285+PK[i];n+=1;mat+=3
  elif p==3:s-=100+PM[MIR[i]];n+=1;mat-=1
  elif p==4:s-=285+PK[MIR[i]];n+=1;mat-=3
 if mat and n<20:s+=(20-n)*3 if mat>0 else-(20-n)*3
 return s
INF=10**9;BUD=14000;TT={};nodes=0
def sr(bd,sd,dep,al,be,ncp,ply):
 global nodes;nodes+=1
 if nodes>BUD:raise TimeoutError
 if ncp>=40:return 0
 mv=gen(bd,sd)
 if not mv:return-100000+ply
 if dep<=0 and not mv[0][1]:return ev(bd)if sd else-ev(bd)
 key=None;tt=None
 if dep>0:
  key=(bytes(bd),sd);tt=TT.get(key)
  if tt and tt[0]>=dep:
   v=tt[1]
   if tt[2]==0:return v
   if tt[2]==1:al=max(al,v)
   else:be=min(be,v)
   if al>=be:return v
 def ms(m):
  s=100000 if tt and tt[3]==m else 0
  for c in m[1]:s+=300 if bd[c]%2==0 else 100
  if not m[1]:
   p=bd[m[0][0]];T=PK if p%2==0 else PM;a,b=m[0][0],m[0][-1]
   if p>2:a,b=MIR[a],MIR[b]
   s+=T[b]-T[a]
  return s
 mv.sort(key=ms,reverse=True)
 best=-INF;bm=None;a0=al
 for m in mv:
  v=-sr(do(bd,m,sd),not sd,dep if m[1] else dep-1,-be,-al,0 if m[1] else ncp+1,ply+1)
  if v>best:best=v;bm=m
  if best>al:al=best
  if al>=be:break
 if dep>0:TT[key]=(dep,best,1 if best>=be else 2 if best<=a0 else 0,bm)
 return best
def pick(bd,sd,ncp):
 global nodes
 if len(TT)>400000:TT.clear()
 W[0]=0
 try:mv=gen(bd,sd)
 except TimeoutError:return None
 if len(mv)<=1:return mv[0]
 nodes=0;best=mv[0];dep=1
 while dep<60:
  try:
   al=-INF;cur=None
   for m in mv:
    v=-sr(do(bd,m,sd),not sd,dep if m[1] else dep-1,-INF,-al,0 if m[1] else ncp+1,1)
    if v>al:al=v;cur=m
  except TimeoutError:break
  best=cur;dep+=1;mv.remove(best);mv.insert(0,best)
 return best
V={'.':0,'b':1,'B':2,'w':3,'W':4}
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  pos=g["position"].split()
  bd=[V[c]for c in pos[0]]
  m=pick(bd,pos[1]=="b",int(pos[2]))
  if m is None:
   mv=max(g["legal_moves"],key=lambda s:sum(1 for k in range(0,len(s)-2,2)if abs(int(s[k+3])-int(s[k+1]))==2))
  else:
   mv="".join(FL[F[i]]+str(R[i]+1)for i in m[0])
   if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
