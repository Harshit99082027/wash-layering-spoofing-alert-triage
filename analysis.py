import random, json, statistics
random.seed(42)
# P1: 10000 alerts, abusive labelled simulated
alerts=[]
for i in range(10000):
    abusive = random.random()<0.04
    if abusive:
        cancel_ratio=random.betavariate(8,2); self_match=random.random()<0.55; flip=random.random()<0.5; size=random.lognormvariate(11,1)
    else:
        cancel_ratio=random.betavariate(2,6); self_match=random.random()<0.03; flip=random.random()<0.08; size=random.lognormvariate(10,1)
    score=(cancel_ratio>0.8)+(self_match)+(flip)+(cancel_ratio>0.6)
    alerts.append(dict(abusive=abusive,score=score,cancel=cancel_ratio,self=self_match,flip=flip))
esc=[a for a in alerts if a['score']>=2]; rev=[a for a in alerts if a['score']==1]
captured=sum(a['abusive'] for a in esc+rev); total_ab=sum(a['abusive'] for a in alerts)
p1=dict(alerts=10000,abusive=total_ab,escalated=len(esc),esc_abusive=sum(a['abusive'] for a in esc),review=len(rev),capture_pct=round(100*captured/total_ab,2),esc_precision=round(100*sum(a['abusive'] for a in esc)/len(esc),1),missed=total_ab-captured,straight=len(alerts)-len(esc)-len(rev))
# P2 insider: 4000 clients trading before events, 120 informed simulated
clients=[]
for i in range(4000):
    informed=random.random()<0.03
    if informed:
        abnormal=random.gauss(4.5,1.5); concentration=random.betavariate(7,3); new_acct=random.random()<0.35
    else:
        abnormal=random.gauss(0,1.2); concentration=random.betavariate(2,5); new_acct=random.random()<0.08
    score=(abnormal>3)+(concentration>0.6)+(new_acct)+(abnormal>2)
    clients.append(dict(informed=informed,score=score,abnormal=abnormal))
flag=[c for c in clients if c['score']>=2]; tot=sum(c['informed'] for c in clients)
p2=dict(clients=4000,informed=tot,flagged=len(flag),flag_informed=sum(c['informed'] for c in flag),capture_pct=round(100*sum(c['informed'] for c in flag)/tot,1),precision=round(100*sum(c['informed'] for c in flag)/len(flag),1))
# P3 case QA 3000 cases
cases=[]
for i in range(3000):
    complete=random.random()<0.72; rationale=random.random()<0.8; evidence=random.random()<0.85
    days=random.expovariate(1/6) if complete else random.expovariate(1/14)
    cases.append(dict(complete=complete and rationale and evidence,days=days,missing=not(complete and rationale and evidence)))
ready=[c for c in cases if c['complete']]
p3=dict(cases=3000,ready_pct=round(100*len(ready)/3000,1),missing=3000-len(ready),median_ready=round(statistics.median(c['days'] for c in ready),1),median_missing=round(statistics.median(c['days'] for c in cases if c['missing']),1),breach10_ready=round(100*sum(c['days']>10 for c in ready)/len(ready),1),breach10_all=round(100*sum(c['days']>10 for c in cases)/3000,1))
print(json.dumps(dict(p1=p1,p2=p2,p3=p3),indent=1))
open('/tmp/saxo.json','w').write(json.dumps(dict(p1=p1,p2=p2,p3=p3)))
