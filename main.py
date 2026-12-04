import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:
   S[i][d]=x*4+y//2
   x+=a;y+=b
   if 0<=x<8 and 0<=y<8:J[i][d]=x*4+y//2
def post(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q) as x:return json.load(x)
DS=[(),(0,1),(0,1,2,3),(2,3),(0,1,2,3)]
def jmps(bd,i,p,pa,cp,s):
 r=[]
 for d in DS[p]:
  m=S[i][d];j=J[i][d];v=bd[m]
  if m>=0 and v and (v>2)==(s>0) and j>=0 and bd[j]==0:
   bd[i]=0;bd[m]=0;bd[j]=p
   cr=(p==1 and j>=28) or (p==3 and j<4)
   if cr:bd[j]=p+1;r.append((pa+[j],cp+[m]))
   else:
    t=jmps(bd,j,p,pa+[j],cp+[m],s)
    r+=t if t else [(pa+[j],cp+[m])]
   bd[i]=p;bd[m]=v;bd[j]=0
 return r
def gen(bd,s):
 c=[];o=[]
 for i,p in enumerate(bd):
  if p and (p<3)==(s>0):
   c+=jmps(bd,i,p,[i],[],s)
   if not c:
    for d in DS[p]:
     j=S[i][d]
     if j>=0 and bd[j]==0:o.append(([i,j],[]))
 return c or o
def ev(bd,s):
 t=0
 for i,p in enumerate(bd):
  if p:
   r=i//4;f=(i%4)*2+(r&1)
   if p%2:
    v=100+((r if p<3 else 7-r))*8+6-abs(2*f-7)
    if r in (0,7):v+=12
    for d in DS[p]:
     j=S[i][d]
     if j>=0 and bd[j]==0:v+=3
   else:v=265+(7-abs(2*r-7))*2+(6-abs(2*f-7))
   t+=v if p<3 else -v
 return t*s
def app(bd,mv):
 pa,cp=mv;p=bd[pa[0]];bd[pa[0]]=0
 for c in cp:bd[c]=0
 e=pa[-1];bd[e]=p+1 if (p==1 and e>=28) or (p==3 and e<4) else p
def und2(bd,mv,pc,caps):
 pa,cp=mv;bd[pa[-1]]=0;bd[pa[0]]=pc
 for c,v in zip(cp,caps):bd[c]=v
TT={};NN=[0];LIM=[12000];KI=[[0,0] for _ in range(64)];HI=[0]*1024
class AB(Exception):pass
def neg(bd,s,d,a,b,pl):
 NN[0]+=1;o=a
 if NN[0]>LIM[0]:raise AB
 if len(TT)>200000:TT.clear()
 k=(bytes(bd),s,d);h=TT.get(k)
 if h:
  if h[1]==0:return h[0]
  if h[1]==1 and h[0]>=b:return h[0]
  if h[1]==2 and h[0]<=a:return h[0]
 mv=gen(bd,s)
 if not mv:return -100000+pl
 cap=len(mv[0][1])>0
 if d<=0 and not cap:return ev(bd,s)
 def key(m):
  pa,cp=m;e=pa[-1];cr=(bd[pa[0]]==1 and e>=28) or (bd[pa[0]]==3 and e<4);q=pa[0]*32+e
  return (-len(cp),-cr,-(KI[pl][0]==q or KI[pl][1]==q),-HI[q],abs(e//4-3.5))
 mv.sort(key=key)
 if h:
  for z in range(len(mv)):
   if mv[z]==h[2]:mv.insert(0,mv.pop(z));break
 best=-10**9;bm=mv[0]
 for z,m in enumerate(mv):
  pc=bd[m[0][0]];caps=[bd[c] for c in m[1]]
  app(bd,m)
  try:
   if z:v=-neg(bd,-s,d-1 if cap or d>0 else 0,-a-1,-a,pl+1)
   else:v=-neg(bd,-s,d-1 if cap or d>0 else 0,-b,-a,pl+1)
   if z and a<v<b:v=-neg(bd,-s,d-1 if cap or d>0 else 0,-b,-a,pl+1)
  except AB:und2(bd,m,pc,caps);raise
  und2(bd,m,pc,caps)
  if v>best:best=v;bm=m
  if best>a:a=best
  if a>=b:
   if not m[1]:
    q=m[0][0]*32+m[0][-1];KI[pl][1]=KI[pl][0];KI[pl][0]=q;HI[q]+=d*d
   break
 TT[k]=(best,0 if o<best<b else 1 if best>=b else 2,bm)
 return best
def choose(pos,legal):
 if len(legal)==1:return legal[0]
 bd=bytearray([{'.':0,'b':1,'B':2,'w':3,'W':4}[c] for c in pos.split()[0]])
 s=1 if pos.split()[1]=='b' else -1
 ms=[]
 for mv in legal:
  pa=[(int(mv[i+1])-1)*4+(ord(mv[i])-97)//2 for i in range(0,len(mv),2)];cp=[]
  for a,b in zip(pa,pa[1:]):
   if abs(a//4-b//4)==2:
    r1=(a//4+b//4)//2;f1=((a%4)*2+((a//4)&1)+(b%4)*2+((b//4)&1))//2
    cp.append(r1*4+f1//2)
  ms.append(((pa,cp),mv))
 best=legal[0];NN[0]=0
 for D in (4,6,8,10):
  bv=-10**9;bb=best
  try:
   for m,mv in ms:
    pc=bd[m[0][0]];caps=[bd[c] for c in m[1]]
    app(bd,m);v=-neg(bd,-s,D-1,-10**9,-bv if bv>-10**9 else 10**9,1);und2(bd,m,pc,caps)
    if v>bv:bv=v;bb=mv
  except AB:break
  best=bb
 return best
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
