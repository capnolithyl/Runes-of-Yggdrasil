"""Independent heuristic simulation, not Unity Spark. Python 3, no dependencies.
Usage: python scripts/yggdrasil_armor_sim.py 60 [output.json]
"""
import random,sys,json,statistics,time
from collections import deque,Counter
from functools import lru_cache
from itertools import product
# name, cost, style (T,B,C), armor, body-relative arrow mask, movement
R=[('Wisp',1,0,2,1,3),('Raven',2,1,2,9,3),('Forest Sprite',3,2,3,5,2),('Spirit Wolf',4,1,4,11,3),('Draugr',5,0,5,11,2),('Cave Bear',6,2,5,15,2),('Jotunn',9,2,8,15,1)]
D=((0,-1),(1,0),(0,1),(-1,0))
NB=[[((q//7+dy)*7+q%7+dx if 0<=q%7+dx<7 and 0<=q//7+dy<7 else -1) for dx,dy in D] for q in range(49)]
DS=[[abs(q%7-v%7)+abs(q//7-v//7) for v in range(49)] for q in range(49)]
@lru_cache(None)
def dirs(mask,ori):return tuple(d for d in range(4) if mask & (1<<((d-ori)%4)))
# unit: owner, kind, position, orientation, mask, armor, ready
P={'balanced':(1.,1.),'fighter':(.8,2.),'rush':(1.6,.35)}
class Match:
 def __init__(self,seed,armor,tile,pol,first,heavy=False):
  self.heavy=heavy;self.armor=armor;self.tile=tile;self.pol=pol;self.first=first;self.own=[-1]*49;self.u={};self.occ={};self.uid=0;self.vp=[0,0];self.rng=random.Random(seed+999);self.s=[Counter(),Counter()];self.fa=None;self.fk=None
  for x in (2,3,4):self.own[42+x]=0;self.own[x]=1
  self.pref=[[random.Random(seed*31+p*7+k).random() for k in range(7)] for p in range(2)]
 def hit(self,a,b,d):
  ac,bc=R[a[1]],R[b[1]]; damage=2 if ac[2]==bc[2] else 4 if (ac[2]+1)%3==bc[2] else 1
  actual=min(damage,b[5]) if self.armor else 0; br=not self.armor or actual==b[5]
  if not br:return [(b[4],b[5]-actual,actual,False)]
  choices=dirs(b[4],b[3]);back=(d+2)%4
  if ac[2]==0:choices=choices[:1] # baseline absolute direction priority
  elif ac[2]==2:choices=(max(choices,key=lambda x:(x==back,NB[b[2]][x]>=0 and self.own[NB[b[2]][x]]!=b[0],-x)),)
  return [(b[4]&~(1<<((x-b[3])%4)),bc[3],actual,True) for x in choices]
 def value(self,b,out):
  m,h,actual,br=out;progress=actual/R[b[1]][3] if self.armor else 1
  return (.65*progress+.9*br+1.15*(m==0))*(.75+.14*R[b[1]][1])
 def forecast(self,a,b,d):
  gain=loss=0;outs=self.hit(a,b,d)
  for out in outs:
   gain+=self.value(b,out);m,h,_,_=out
   if m and (d+2)%4 in dirs(m,b[3]):
    bb=b[:];bb[4:6]=[m,h];ret=self.hit(bb,a,(d+2)%4);loss+=sum(self.value(a,x) for x in ret)/len(ret)
  return (gain-.53*loss)/len(outs)
 def strike(self,aid,bid,d,init):
  a,b=self.u[aid],self.u[bid];outs=self.hit(a,b,d);m,h,act,br=self.rng.choice(outs) if len(outs)>1 else outs[0];b[4:6]=[m,h];s=self.s[a[0]];s['breaks']+=br;s['kills']+=not m
  if init:
   s['attacks']+=1;s['target_'+R[b[1]][0]]+=1;s['attack_breaks']+=br;s['attack_kills']+=not m;s['gross_rp']+=R[b[1]][1]*(.1*act+.5*br+(not m))
  else:s['counters']+=1
  if not m:
   if self.fk is None:self.fk=self.round
   del self.occ[b[2]];del self.u[bid]
  return not m
 def capture(self,a):
  return [v for d in dirs(a[4],a[3]) if (v:=NB[a[2]][d])>=0 and self.own[v]!=a[0] and (v not in self.occ or self.u[self.occ[v]][0]==a[0])]
 def best(self,p,ap):
  cw,fw=P[self.pol[p]];best=0;act=None;friends=[(i,a) for i,a in self.u.items() if a[0]==p];enemies=[a[2] for a in self.u.values() if a[0]!=p];land=[q for q,o in enumerate(self.own) if o!=p and (q not in self.occ or self.u[self.occ[q]][0]==p)];ed=[min((DS[q][v] for v in enemies),default=6) for q in range(49)];ld=[min((DS[q][v] for v in land),default=6) for q in range(49)]
  def consider(v,a):
   nonlocal best,act
   if v>best+1e-9:best=v;act=a
  for i,a in friends:
   if not a[6]:continue
   start=(a[2],a[3],0);queue=deque([(start,0)]);seen={start};endpoints=set();oldn=len(self.capture(a));mv=R[a[1]][5]
   while queue:
    (q,o,moved),c=queue.popleft();ds=dirs(a[4],o)
    if (q,o) not in endpoints:
     endpoints.add((q,o));aa=a[:];aa[2:4]=[q,o];ts=self.capture(aa);n=len(ts);att=[(d,self.occ[v]) for d in ds if (v:=NB[q][d]) in self.occ and self.u[self.occ[v]][0]!=p]
     pv=.13*cw*(ld[a[2]]-ld[q])+.17*fw*(ed[a[2]]-ed[q])+.05*(n-oldn)+.1*fw*len(att)
     if c:consider(pv-.11*c-.05,('wait',i,q,o,c,None))
     cc=n if self.tile else 1
     if n and c+cc<=ap:consider(cw*1.1*sum(1.28 if self.own[v]>=0 else 1 for v in ts)+pv-.22*(c+cc),('capture',i,q,o,c+cc,None))
     if c<ap:
      for d,bid in att:consider(fw*self.forecast(aa,self.u[bid],d)+pv-.22*(c+1),('attack',i,q,o,c+1,(bid,d)))
    if c>=ap:continue
    opts=[(q,(o+1)%4,moved),(q,(o-1)%4,moved)]
    if moved<mv:opts += [(v,o,moved+1) for d in ds if (v:=NB[q][d])>=0 and (v not in self.occ or self.occ[v]==i)]
    for st in opts:
     if st not in seen:seen.add(st);queue.append((st,c+1))
  free=10-sum(R[a[1]][1] for i,a in friends)
  if free:
   for q,o in enumerate(self.own):
    if o!=p or q in self.occ:continue
    ori=0 if p==0 else 2
    for k,(_,cost,style,hp,mask,mv) in enumerate(R):
     if cost>min(free,ap):continue
     # Stress-test recruitment doctrine: require a heavy first unit, then normal play.
     if self.heavy and not self.s[p]['summons'] and k != (5 if self.pref[p][5] > self.pref[p][6] else 6):continue
     ds=dirs(mask,ori);n=sum(self.own[v]!=p and (v not in self.occ or self.u[self.occ[v]][0]==p) for d in ds if (v:=NB[q][d])>=0);att=sum(v in self.occ and self.u[self.occ[v]][0]!=p for d in ds if (v:=NB[q][d])>=0)
     v=.32+.16*len(ds)+.09*mv+.16*cw*n+.10*cw*(4-min(ld[q],4))+.13*fw*(4-min(ed[q],4))+.13*fw*att+.38*self.pref[p][k]+.19*min(free,5)-.085*cost-.10*sum(a[1]==k for i,a in friends)-.18*len(friends)+(.9 if not friends else 0)
     consider(v,('summon',k,q,ori,cost,None))
  return act
 def eliminated(self):
  for p in range(2):
   if not any(a[0]==p for a in self.u.values()) and not any(o==p and q not in self.occ for q,o in enumerate(self.own)):return 1-p
  return None
 def play(self):
  w=None;limit=False
  for self.round in range(1,21):
   for p in (self.first,1-self.first):
    ap=10
    for a in self.u.values():
     if a[0]==p:a[6]=True
    while ap:
     ac=self.best(p,ap)
     if not ac:break
     kind,i,q,o,c,detail=ac;ap-=c;assert ap>=0 and c>0
     if kind=='summon':
      self.uid+=1;self.u[self.uid]=[p,i,q,o,R[i][4],R[i][3],False];assert q not in self.occ and self.own[q]==p;self.occ[q]=self.uid;self.s[p]['summons']+=1;self.s[p]['summon_'+R[i][0]]+=1
     else:
      a=self.u[i];assert a[6]
      if a[2]!=q:del self.occ[a[2]];assert q not in self.occ;self.occ[q]=i
      a[2:4]=[q,o];a[6]=False
      if kind=='capture':
       ts=self.capture(a);assert ts;self.s[p]['captures']+=1;self.s[p]['tiles']+=len(ts)
       for v in ts:self.own[v]=p
      elif kind=='attack':
       b,d=detail;assert NB[q][d]==self.u[b][2] and d in dirs(a[4],o)
       if self.fa is None:self.fa=self.round
       dead=self.strike(i,b,d,True)
       if not dead and (d+2)%4 in dirs(self.u[b][4],self.u[b][3]):self.strike(b,i,(d+2)%4,False)
      else:self.s[p]['waits']+=1
     w=self.eliminated()
     if w is not None:break
    self.s[p]['unused_ap']+=ap
    if w is not None:break
    self.vp[p]+=self.own.count(p)
   if w is not None:break
   if max(self.vp)>=100:break
  if w is None:
   limit=max(self.vp)<100;w=0 if self.vp[0]>self.vp[1] else 1 if self.vp[1]>self.vp[0] else -1
  return dict(rounds=self.round,winner=w,vp=self.vp,stats=[dict(s) for s in self.s],first_attack=self.fa,first_kill=self.fk,round_limit=limit,elimination=self.eliminated() is not None)
def summary(rs,pol):
 mean=lambda v:round(statistics.mean(v),2) if v else None
 totals=lambda k:[sum(r['stats'][p].get(k,0) for p in range(2)) for r in rs]
 o={'n':len(rs),'rounds':mean([r['rounds'] for r in rs]),'attack_matches':sum(r['first_attack'] is not None for r in rs),'kill_matches':sum(r['first_kill'] is not None for r in rs),'first_attack_round':mean([r['first_attack'] for r in rs if r['first_attack'] is not None]),'first_kill_round':mean([r['first_kill'] for r in rs if r['first_kill'] is not None]),'limits':sum(r['round_limit'] for r in rs),'eliminations':sum(r['elimination'] for r in rs),'ties':sum(r['winner']==-1 for r in rs)}
 for k in ['attacks','attack_breaks','attack_kills','counters','breaks','kills','captures','tiles','gross_rp','summons']:o[k]=mean(totals(k))
 o['attack_share']=round(sum(totals('attacks'))/max(1,sum(totals('attacks'))+sum(totals('captures'))),3);o['breaks_per_attack']=round(sum(totals('attack_breaks'))/max(1,sum(totals('attacks'))),3);o['recruits']={name:sum(totals('summon_'+name)) for name,*_ in R};o['targets']={name:sum(totals('target_'+name)) for name,*_ in R}
 if pol[0]!=pol[1]:
  o['fighter_wins']=sum(r['winner']==r['fighter'] for r in rs)
  for k in ['attacks','attack_kills','gross_rp','captures']:o['fighter_'+k]=mean([r['stats'][r['fighter']].get(k,0) for r in rs]);o['rush_'+k]=mean([r['stats'][1-r['fighter']].get(k,0) for r in rs])
  o['fighter_vp']=mean([r['vp'][r['fighter']] for r in rs]);o['rush_vp']=mean([r['vp'][1-r['fighter']] for r in rs])
 return o
if __name__=='__main__':
 n=int(sys.argv[1]) if len(sys.argv)>1 else 12;results={};raw={};t=time.time()
 for tile,armor,pol,heavy in [(t,a,p,False) for t,a,p in product([False,True],[True,False],[('balanced','balanced'),('fighter','rush'),('fighter','fighter')])] + [(True,a,p,True) for a,p in product([True,False],[('balanced','balanced'),('fighter','rush'),('fighter','fighter')])]:
  key=f'{"tile" if tile else "flat"}_{"armor" if armor else "noarmor"}_{pol[0]}_{pol[1]}'+('_heavy' if heavy else '');rs=[]
  for seed in range(n):
   pp=pol if seed%2==0 else pol[::-1];r=Match(seed,armor,tile,pp,(seed//2)%2,heavy).play();r['seed']=seed;r['fighter']=pp.index('fighter') if 'fighter' in pp else None;rs.append(r)
  raw[key]=rs;results[key]=summary(rs,pol);print(key,json.dumps(results[key]),flush=True)
  with open(sys.argv[2] if len(sys.argv)>2 else 'yggdrasil_armor_results.json','w') as f:json.dump({'summary':results,'matches':raw},f,indent=2)
 print('runtime',time.time()-t)
