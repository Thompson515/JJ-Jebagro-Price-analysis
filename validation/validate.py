"""Reproduce the historical cost validation offline. Run python3 validate.py."""
from pathlib import Path
from datetime import date,timedelta
from statistics import mean,median
import csv,math
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'data'
V1=(.570000,.305055,1.047500,1.373844,.499000,.017856)
V0=(.56,.32,1.06,1.19,.4625,.0165)
NAMES=['A6 anchored','B fixed','B monthly','B quarterly','V0 anchored','Hold cost','A full']
def read(f):
 with (DATA/f).open(encoding='utf-8-sig') as inf:return list(csv.reader(inf))[1:]
def write(f,head,rows):
 with (ROOT/f).open('w',newline='',encoding='utf-8-sig') as out:
  w=csv.writer(out);w.writerow(head);w.writerows(rows)
def number(v):return None if v=='' else float(v)
def basket(v,w):
 if any(p is None for p in v):return None
 return sum(p*q for p,q in zip(v,w))
def quarter(d):return d[:4]+'-'+f'{((int(d[5:7])-1)//3)*3+1:02d}-01'
def sign(v):return 1 if v>1e-7 else -1 if v<-1e-7 else 0
def models():
 raw=read('benchmark-observations.csv');out=[]
 for i,r in enumerate(raw):
  day,id,pub,avail,kind=r[:5];v=list(map(number,r[5:11]));gross,net,market=map(number,r[11:14])
  six=basket(v,V1);two=basket(v[:2],V1[:2]);old=basket(v,V0)
  # Only reports already public strictly before the refresh cutoff can set a residual.
  allowed=[p for p in out if p['kind'] in ('Anchor','Pair') and p['release']<day and p['date']<day]
  def at(cut,need):
   eligible=[p for p in allowed if p['release']<cut and p[need] is not None]
   return eligible[-1] if eligible else None
  prior=[p for p in out if p['kind'] not in ('Independent','Conflict') and p['pub']<day and p['date']<day]
  prev=prior[-1] if prior else None
  anchor=out[0] if out else None
  monthly=at(day[:7]+'-01','two');qtr=at(quarter(day),'two') or (anchor if anchor and anchor['release']<day else None)
  netcal=at(day[:7]+'-01','net')
  def adj(raw,ref,key,target='gross'):
   if raw is not None and ref and ref[target] is not None:return raw+ref[target]-ref[key]
  estimates=[adj(six,anchor,'six'),adj(two,anchor,'two'),adj(two,monthly,'two'),adj(two,qtr,'two'),adj(old,anchor,'old'),prev['gross'] if prev else None,None]
  # The input file has no verified plant auxiliary, manufacturing and recovery accounts.
  # Excel exposes editable fields for all three before A full can yield a cost.
  x=dict(date=day,id=id,pub=pub,release=max(pub,avail),kind=kind,v=v,gross=gross,net=net,market=market,six=six,two=two,old=old,models=estimates,
     netB=adj(two,netcal,'two','net'),mon=monthly['i'] if monthly else None,qtr=qtr['i'] if qtr else None,netref=netcal['i'] if netcal else None,
     prev=prev['i'] if prev else None,base=prev['gross'] if prev else None,i=i,
     independent=kind=='Independent',common=kind=='Pair' and six is not None,live=kind=='Pair' and six is not None and day>='2024-12-02' and avail<=day)
  out.append(x)
 return out
def scopes(x):
 period=x['date'][:7]
 if x['kind'] in ('Pair','Two proxies','Target only'):yield 'Eligible per model'
 yield 'All paired' if x['common'] else 'Other'
 if x['common']:
  if period in ('2022-04','2022-05'):yield 'Apr–May 2022'
  if period=='2024-12':yield 'Dec 2024'
  if '2026-09'<=period<='2026-11':yield 'Sep–Nov 2026'
  if x['live']:yield 'Point-in-time subset'
 if x['kind']=='Independent':yield 'External publisher'
 if x['kind']=='Two proxies':yield 'Two-price proxies'
def metrics(records,model,scope):
 s=[x for x in records if scope in scopes(x) and x['models'][model] is not None]
 if not s:return [0]+[None]*9
 err=[x['models'][model]-x['gross'] for x in s];ab=list(map(abs,err))
 hits=[sign(x['models'][model]-x['base'])==sign(x['gross']-x['base']) for x in s if x['base'] is not None]
 return [len(s),mean(ab),math.sqrt(mean(e*e for e in err)),mean(abs(e/x['gross']) for x,e in zip(s,err)),mean(hits) if hits else None,len(hits),max(ab),*[mean(v<=j for v in ab) for j in [500,1000,1500]]]
SCOPES=['All paired','Eligible per model','Apr–May 2022','Dec 2024','Sep–Nov 2026','Point-in-time subset','External publisher','Two-price proxies']
if __name__=='__main__':
 observations=models()
 write('model-results.csv',['Observation','Class','Source','Target pre-credit','Target net','A six-input subtotal','B two-input subtotal',*NAMES,'B monthly net (separate calibration)','Prior cost observed','Monthly K anchor','Quarterly K anchor'],[[x['date'],x['kind'],x['id'],x['gross'],x['net'],x['six'],x['two'],*x['models'],x['netB'],*[observations[x[k]]['date'] if x[k] is not None else '' for k in ('prev','mon','qtr')]] for x in observations])
 write('scorecard.csv',['Population','Model','N','MAE','RMSE','MAPE fraction','Direction hit fraction','Direction N','Max abs error','Within 500 fraction','Within 1000 fraction','Within 1500 fraction'],[[s,name,*metrics(observations,j,s)] for s in SCOPES for j,name in enumerate(NAMES)])
 for j,name in enumerate(NAMES):print(name,metrics(observations,j,'All paired'))
