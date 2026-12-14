"""Compare after-credit INDUSTRY benchmarks only. Requires validate.py beside this file."""
from statistics import mean
from validate import models,write,basket,V1,V0,sign
def net_tests():
 matched=[x for x in models() if x['kind']=='Pair' and x['net'] is not None and x['six'] is not None]
 records=[]
 for x in matched:
  past=[p for p in matched if p['date']<x['date'] and p['release']<x['date']]
  if not past:continue
  a=past[0];eligible=[p for p in past if p['release']<x['date'][:7]+'-01']
  latest=eligible[-1] if eligible else a
  preds=[x['six']+a['net']-a['six'],x['two']+a['net']-a['two'],x['two']+latest['net']-latest['two'],x['old']+a['net']-a['old'],past[-1]['net']]
  records.append((x,a,latest,past[-1],preds))
 return records
def run():
 records=net_tests(); names=['A6 net anchor','B net fixed','B net monthly','V0 net anchor','Hold net cost']
 write('net-cost-checks.csv',['Date','Observed net','First net reference','Monthly net reference',*names],[[x['date'],x['net'],a['date'],m['date'],*pr] for x,a,m,last,pr in records])
 scores=[]
 for j,n in enumerate(names):
  pairs=[(pr[j],x['net'],last['net']) for x,a,m,last,pr in records]
  err=[abs(p-y) for p,y,b in pairs]
  scores.append([n,len(err),mean(err),mean(e*e for e in err)**.5,mean(e/y for e,(p,y,b) in zip(err,pairs)),mean(sign(p-b)==sign(y-b) for p,y,b in pairs),max(err),*[mean(e<=l for e in err) for l in [500,1000,1500]]])
 write('net-cost-scores.csv',['Model','N','MAE','RMSE','MAPE fraction','Direction fraction','Max error','Within 500','Within 1000','Within 1500'],scores)
 return scores
if __name__=='__main__':print(*run(),sep='\n')
