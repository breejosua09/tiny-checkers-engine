import json,os,sys,urllib.request,urllib.error
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r)as f:return json.load(f)
 except urllib.error.HTTPError as e:sys.exit(str(e.code))
RC=[(i//4,(i%4)*2+(i//4&1))for i in range(32)]
IX={v:k for k,v in enumerate(RC)}
DD=((-1,-1),(-1,1),(1,-1),(1,1))
NS=[];JS=[]
for r,c in RC:
 ns=[];js=[]
 for dr,dc in DD:
  m=IX.get((r+dr,c+dc),-1);js.append(IX.get((r+2*dr,c+2*dc),-1)if m>=0 else -1);ns.append(m)
 NS.append(ns);JS.append(js)
FL="abcdefgh"
def sn(i):return FL[RC[i][1]]+str(RC[i][0]+1)
def ds(p):return(2,3)if p==1 else(0,1)if p==3 else(0,1,2,3)
def cap(bd,i,p,en,path,cp,out):
 ex=0
 for d in ds(p):
  m=NS[i][d];l=JS[i][d]
  if l>=0 and not bd[l] and bd[m]in en:
   ex=1;v=bd[m];bd[m]=0;bd[i]=0;bd[l]=p
   if(p==1 and RC[l][0]==7)or(p==3 and RC[l][0]==0):out.append((tuple(path+[l]),tuple(cp+[m]),1))
   else:cap(bd,l,p,en,path+[l],cp+[m],out)
   bd[m]=v;bd[i]=p;bd[l]=0
 if not ex and cp:out.append((tuple(path),tuple(cp),0))
def gen(bd,s,co=0):
 ow=(1,2)if s==0 else(3,4);en=(3,4)if s==0 else(1,2);out=[]
 for i in range(32):
  if bd[i]in ow:cap(bd,i,bd[i],en,[i],[],out)
 if out or co:return out
 ms=[]
 for i in range(32):
  p=bd[i]
  if p in ow:
   for d in ds(p):
    j=NS[i][d]
    if j>=0 and not bd[j]:ms.append(((i,j),(),1 if(p==1 and RC[j][0]==7)or(p==3 and RC[j][0]==0)else 0))
 return ms
def apl(bd,mv):
 pa,cp,cr=mv;b=list(bd);p=b[pa[0]];b[pa[0]]=0
 for c in cp:b[c]=0
 b[pa[-1]]=p+1 if cr else p;return b
ADV=(0,0,3,7,12,19,38,0)
PM=[];PK=[]
for i,(r,c)in enumerate(RC):
 PM.append(ADV[r]+(5 if c in(3,4)else 0)+(7 if r==0 else 0))
 PK.append((6 if 2<=r<=5 else 0)+(6 if c in(3,4)else 2))
def ev(bd):
 s=0;t=0
 for i,p in enumerate(bd):
  if p==1:s+=100+PM[i];t+=1
  elif p==2:s+=285+PK[i];t+=1
  elif p==3:s-=100+PM[31-i];t+=1
  elif p==4:s-=285+PK[31-i];t+=1
 if t<=12:s+=s*(12-t)//30
 return s
TT={};KIL={};HIS={};ND=[0];BUD=20000
class TO(Exception):pass
def qs(bd,s,a,b,nc):
 ND[0]+=1
 if ND[0]>BUD:raise TO
 if nc>=40:return 0
 cp=gen(bd,s,1)
 if not cp:
  if not gen(bd,s):return -999999
  return ev(bd)if s==0 else -ev(bd)
 be=-10**9
 cp.sort(key=lambda mv:sum(200 if bd[c]in(2,4)else 100 for c in mv[1]),reverse=True)
 for mv in cp:
  v=-qs(apl(bd,mv),1-s,-b,-a,0)
  if v>be:be=v
  if v>a:a=v
  if a>=b:break
 return be
def sr(bd,s,d,a,b,pl,nc):
 ND[0]+=1
 if ND[0]>BUD:raise TO
 if nc>=40:return 0
 if d<=0:return qs(bd,s,a,b,nc)
 k=(bytes(bd),s,nc//10);e=TT.get(k);tm=None
 if e:
  if e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1:a=max(a,e[1])
   else:b=min(b,e[1])
   if a>=b:return e[1]
  tm=e[3]
 ms=gen(bd,s)
 if not ms:return -999999+pl
 def sc(mv):
  v=0
  if mv==tm:v+=10**7
  for c in mv[1]:v+=60000+(20000 if bd[c]in(2,4)else 0)
  if mv[2]:v+=40000
  if mv in KIL.get(pl,()):v+=30000
  return v+HIS.get(mv,0)//16
 ms.sort(key=sc,reverse=True)
 be=-10**9;bm=ms[0];a0=a
 for n,mv in enumerate(ms):
  r=1 if d>2 and n>1 and not mv[1]else 0
  v=-sr(apl(bd,mv),1-s,d-1-r,-b,-a,pl+1,0 if mv[1]else nc+1)
  if r and v>a:v=-sr(apl(bd,mv),1-s,d-1,-b,-a,pl+1,0 if mv[1]else nc+1)
  if v>be:be=v;bm=mv
  if v>a:a=v
  if a>=b:
   if not mv[1]:
    kl=KIL.setdefault(pl,[]);kl.insert(0,mv);del kl[2:];HIS[mv]=HIS.get(mv,0)+d*d
   break
 TT[k]=(d,be,0 if a0<be<b else 1 if be>a0 else 2,bm);return be
def choose(bd,s,nc):
 ms=gen(bd,s)
 if len(ms)==1:return ms[0]
 if len(TT)>300000:TT.clear()
 ND[0]=0;best=ms[0]
 for d in range(1,64):
  try:v=sr(bd,s,d,-10**9,10**9,0,nc)
  except TO:break
  best=TT[(bytes(bd),s,nc//10)][3]
  if ND[0]>BUD:break
 return best
def parse(pos):
 f=pos.split();bd=[{'.':0,'b':1,'B':2,'w':3,'W':4}[c]for c in f[0]]
 return bd,0 if f[1]=='b'else 1,int(f[2])
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  bd,s,nc=parse(g["position"]);mv=choose(bd,s,nc)
  st="".join(sn(i)for i in mv[0])
  if st not in g["legal_moves"]:st=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":st})
