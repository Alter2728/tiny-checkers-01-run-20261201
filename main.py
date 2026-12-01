import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
SQ=[(i//4,(i%4)*2+(i//4)%2) for i in range(32)]
def IX(r,f):return r*4+f//2
def ok(r,f):return 0<=r<8 and 0<=f<8
ST=[];JM=[]
for r,f in SQ:
 s=[];j=[]
 for dr,df in ((1,1),(1,-1),(-1,1),(-1,-1)):
  s.append(IX(r+dr,f+df) if ok(r+dr,f+df) else -1)
  j.append((IX(r+dr,f+df),IX(r+2*dr,f+2*df)) if ok(r+2*dr,f+2*df) else (-1,-1))
 ST.append(s);JM.append(j)
NM=["abcdefgh"[f]+str(r+1) for r,f in SQ]
ADV=(3,1,3,5,8,12,17,25)
PM=[ADV[r]+(3 if 1<f<6 else 0)+(2 if f in (3,4) else 0) for r,f in SQ]
PK=[(min(f,7-f)+min(r,7-r))*3 for r,f in SQ]
V=[[100+x for x in PM],[190+x for x in PK],[-100-PM[IX(7-SQ[i][0],7-SQ[i][1])] for i in range(32)],[-190-x for x in PK]]
MV=(100,190,-100,-190);DR=((0,1),(2,3));ALL=(0,1,2,3);MT=100000;BG=14000
def G(B,sd):
 mm,mk=B[2*sd],B[2*sd+1];en=B[2-2*sd]|B[3-2*sd];occ=mm|mk|en;out=[];far=7-7*sd
 def dfs(sq,occ,en,path,cap,king,j):
  ext=0
  for d in (ALL if king else DR[sd]):
   mid,land=JM[sq][d]
   if land>=0 and en>>mid&1 and not occ>>land&1:
    ext=1;nc=cap|(1<<mid)
    if not king and SQ[land][0]==far:out.append((path+(land,),nc,True,king))
    else:dfs(land,(occ^(1<<sq)|(1<<land))&~(1<<mid),en&~(1<<mid),path+(land,),nc,king,j+1)
  if not ext and j:out.append((path,cap,False,king))
 x=mm|mk
 while x:
  sq=(x&-x).bit_length()-1;x&=x-1;dfs(sq,occ,en,(sq,),0,bool(mk>>sq&1),0)
 if out:return out
 x=mm|mk
 while x:
  sq=(x&-x).bit_length()-1;x&=x-1;king=bool(mk>>sq&1)
  for d in (ALL if king else DR[sd]):
   t=ST[sq][d]
   if t>=0 and not occ>>t&1:out.append(((sq,t),0,SQ[t][0]==far and not king,king))
 return out
def A(B,sd,mv):
 B=B[:];path,cap,crown,king=mv
 B[2*sd+king]&=~(1<<path[0]);B[2*sd+(king or crown)]|=1<<path[-1]
 B[2-2*sd]&=~cap;B[3-2*sd]&=~cap
 return B
def E(B,sd):
 s=0;mat=0;n=0
 for k,Bk in enumerate(B):
  c=Bk.bit_count();n+=c;mat+=MV[k]*c;Vk=V[k];x=Bk
  while x:
   i=(x&-x).bit_length()-1;x&=x-1;s+=Vk[i]
 s+=mat*(24-n)//32
 return -s if sd else s
TT={};H={};N=0;Abort=Exception
def S(B,sd,nc,pl,dp,al,be):
 global N;N+=1
 if N>BG:raise Abort
 if nc>=40:return 0
 ms=G(B,sd)
 if not ms:return -MT+pl
 if dp<=0 and not ms[0][1]:return E(B,sd)
 if pl>=400:return 0
 if dp>=4 and not ms[0][1] and B[2*sd] and E(B,sd)>=be:
  if -S(B,1-sd,nc+1,pl+1,dp-3,-be,1-be)>=be:return be
 key=tuple(B)+(sd,nc>30 and nc or 0);ent=TT.get(key);tm=ent and ent[3]
 if ent and ent[0]>=dp:
  if ent[2]==0:return ent[1]
  if ent[2]==1:al=max(al,ent[1])
  else:be=min(be,ent[1])
  if al>=be:return ent[1]
 em,ek=B[2-2*sd],B[3-2*sd]
 ms.sort(key=lambda mv:(mv==tm,(mv[1]&em).bit_count()+3*(mv[1]&ek).bit_count()+mv[2],H.get(mv[0][0]*32+mv[0][-1],0)),reverse=True)
 bs=-MT-1;bmv=None;a0=al
 for i,mv in enumerate(ms):
  nb=A(B,sd,mv);nn=0 if mv[1] else nc+1
  if i==0:v=-S(nb,1-sd,nn,pl+1,dp-1,-be,-al)
  else:
   rd=dp-1-(dp>=3 and i>=3 and not mv[1] and not mv[2])
   v=-S(nb,1-sd,nn,pl+1,rd,-al-1,-al)
   if al<v<be:v=-S(nb,1-sd,nn,pl+1,dp-1,-be,-al)
  if v>bs:bs=v;bmv=mv
  if v>al:al=v
  if al>=be:
   if not mv[1]:k=mv[0][0]*32+mv[0][-1];H[k]=H.get(k,0)+dp*dp
   break
 TT[key]=(max(dp,0),bs,0 if a0<bs<be else (1 if bs>=be else 2),bmv)
 return bs
def n_(mv):return "".join(NM[i] for i in mv[0])
def C(pos,lg,pl):
 f=pos.split();sd=f[1]=="w";nc=int(f[2]);B=[0,0,0,0]
 for i,ch in enumerate(f[0]):
  if ch in "bBwW":B["bBwW".index(ch)]|=1<<i
 ms=G(B,sd)
 if len(ms)==1:return n_(ms[0])
 global N;N=0;best=ms[0]
 if len(TT)>15e4:TT.clear()
 try:
  for dp in range(1,64):
   al=-MT-1
   for mv in [best]+[m for m in ms if m!=best]:
    v=-S(A(B,sd,mv),1-sd,0 if mv[1] else nc+1,pl+1,dp-1,-MT-1,-al)
    if v>al:al=v;cur=mv
   best=cur
   if abs(al)>MT-500:break
 except Abort:pass
 nm=n_(best);return nm if nm in lg else lg[0]
def P(p,b):
 q=urllib.request.Request(U+p,json.dumps(b).encode(),{"content-type":"application/json"})
 with urllib.request.urlopen(q) as r:return json.load(r)
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"],g["plies"])})
