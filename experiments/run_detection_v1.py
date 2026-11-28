"""v1 이상 탐지: 강의식 Z-score · PCA 재구성오차 · K-means 거리 (test2 는 설정 고정 후 1회 평가).

원 코드: 팀 원본 HAI_Project/run.py (최지혜 님 작성, BAZE Mindlogic 생성 코드, commit ff899ba).
[통합 2026-11-29] 같은 run.py 에 있던 Apriori/PCY·MinHash/LSH 부분은 patterns/, retrieval/ 로
옮겨졌으므로 지우고, 탐지 부분만 이 파일로 옮겼다. 탐지 계산 코드는 바꾸지 않았다.
원본 run.py 결과와 탐지 결과 파일이 같은지 tools/compare_results.py 로 확인했다 (README 참고).

실행 (저장소 최상위): python -m experiments.run_detection_v1 --data data --out results/detection_v1
v6 비교 실험은 experiments/run_detection.py 이다.
"""
import argparse, json, time, sys
from pathlib import Path
import numpy as np
import pandas as pd

from common.config import SEED, HAI_COMMIT as COMMIT
from common.data import download_hai as acquire, load_and_check
from common.preprocess import fit_scaler, transform as scale

def intervals(y):
 a=np.asarray(y,dtype=bool);d=np.diff(np.r_[False,a,False].astype(int))
 return list(zip(np.where(d==1)[0],np.where(d==-1)[0]))
def metrics(y,p):
 y=np.asarray(y,dtype=bool);p=np.asarray(p,dtype=bool)
 tp=int((y&p).sum());fp=int((~y&p).sum());fn=int((y&~p).sum());tn=int((~y&~p).sum())
 precision=tp/max(tp+fp,1);recall=tp/max(tp+fn,1)
 delays=[int(np.flatnonzero(p[a:b])[0]) for a,b in intervals(y) if p[a:b].any()]
 false_runs=len(intervals(p&~y))
 return dict(precision=precision,recall=recall,f1=2*precision*recall/max(precision+recall,1e-15),accuracy=(tp+tn)/len(y),tp=tp,fp=fp,fn=fn,tn=tn,event_recall=len(delays)/max(len(intervals(y)),1),detected_events=len(delays),events=len(intervals(y)),delay_median_s=float(np.median(delays)) if delays else None,false_alarms_per_normal_hour=false_runs/max((~y).sum()/3600,1e-15),false_positive_seconds_per_normal_hour=fp/max((~y).sum()/3600,1e-15))
def sqdist(x,c):
 return np.maximum((x*x).sum(1)[:,None]+(c*c).sum(1)[None,:]-2*x@c.T,0)
def kfit(x,k):
 rng=np.random.default_rng(SEED);x=x[rng.choice(len(x),min(30000,len(x)),replace=False)]
 c=x[rng.choice(len(x),k,replace=False)].copy()
 for _ in range(40):
  lab=sqdist(x,c).argmin(1);new=np.array([x[lab==j].mean(0) if (lab==j).any() else c[j] for j in range(k)])
  if np.max(np.abs(new-c))<1e-5:break
  c=new
 return c

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--data',default='data');ap.add_argument('--out',default='results/detection_v1');ap.add_argument('--download',action='store_true');args=ap.parse_args()
 data=Path(args.data);out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
 if args.download:acquire(data)
 started=time.perf_counter()
 # 파일 읽기·SHA-256·1초 연속·레이블 정렬 검사 → common/data.py load_and_check
 frames,manifest,stats,cols=load_and_check(data)
 train=frames['hai-train1.csv']
 # train1 앞 60% 기준 중앙값·평균·표준편차, 상수 변수 std=1 → common/preprocess.py fit_scaler
 x=train[cols].to_numpy(float);scaler=fit_scaler(x)
 cut=scaler.cut;med=scaler.median;mu=scaler.mean;sd=scaler.std;constant=scaler.constant
 def transform(arr):return scale(arr,scaler)
 z=transform(x);cal=z[cut:];zf=z[:cut]
 dev=transform(frames['hai-test1.csv'][cols].to_numpy(float));test=transform(frames['hai-test2.csv'][cols].to_numpy(float))
 yd=frames['label-test1.csv'].label.to_numpy(int);yt=frames['label-test2.csv'].label.to_numpy(int)
 pd.DataFrame({'feature':cols,'fit_mean':mu,'fit_std_used':sd,'constant_in_fit':constant,'fit_median':med}).to_csv(out/'features.csv',index=False)
 # Models trained only on first 60% train1. Normal threshold calibration on last 40%.
 ev,evec=np.linalg.eigh(np.cov(zf,rowvar=False));order=np.argsort(ev)[::-1];ev=ev[order];evec=evec[:,order]
 model_scores={};grid=[];final=[];chosen={}
 model_scores['Z-score']=(np.max(abs(cal),1),np.max(abs(dev),1),np.max(abs(test),1),{'kind':'max_abs_z'})
 for ratio in [.90,.95,.99]:
  r=int(np.searchsorted(np.cumsum(ev)/ev.sum(),ratio)+1);v=evec[:,:r]
  def score(a):return np.maximum((a*a).sum(1)-((a@v)**2).sum(1),0)/a.shape[1]
  model_scores[f'PCA-{ratio}']=(score(cal),score(dev),score(test),{'variance':ratio,'rank':r})
 for k in [4,8,16]:
  c=kfit(zf,k)
  def score(a):return np.concatenate([sqdist(a[i:i+10000],c).min(1) for i in range(0,len(a),10000)])
  model_scores[f'K-means-{k}']=(score(cal),score(dev),score(test),{'k':k})
 for name,(sc,ds,ts,params) in model_scores.items():
  for q in [.95,.975,.99,.995,.999]:
   th=float(np.quantile(sc,q));m=metrics(yd,ds>th)
   grid.append(dict(model=name,quantile=q,threshold=th,**params,**m))
 for family,prefix in [('Z-score','Z-score'),('PCA','PCA-'),('K-means','K-means-')]:
  candidates=[r for r in grid if r['model'].startswith(prefix)]
  best=sorted(candidates,key=lambda r:(-r['f1'],r['model'],r['quantile']))[0];name=best['model'];th=best['threshold']
  chosen[family]=best;sc,ds,ts,params=model_scores[name]
  final.append(dict(model=family,setting=name,threshold=th,**metrics(yt,ts>th)))
  # timeline summary at 60-sec bins retains maximum score and any attack.
  pd.DataFrame({'second':np.arange(len(yt)),'score':ts,'prediction':(ts>th).astype(int),'label':yt}).to_csv(out/(family.replace('-','')+'_test2_scores.csv.gz'),index=False,compression='gzip')
  events=[]
  for a,b in intervals(yt):
   hits=np.flatnonzero(ts[a:b]>th);events.append(dict(start=str(frames['hai-test2.csv'].timestamp.iloc[a]),end=str(frames['hai-test2.csv'].timestamp.iloc[b-1]),duration_s=b-a,detected=bool(len(hits)),delay_s=int(hits[0]) if len(hits) else None))
  pd.DataFrame(events).to_csv(out/(family.replace('-','')+'_events.csv'),index=False)
 final.append(dict(model='Always normal',setting='constant zero',threshold=None,**metrics(yt,np.zeros_like(yt))))
 pd.DataFrame(grid).to_csv(out/'development_grid.csv',index=False);pd.DataFrame(final).to_csv(out/'detection_test2.csv',index=False)
 desc=[]
 for name,lab in [('test1',yd),('test2',yt)]:desc.append(dict(split=name,rows=len(lab),attack_seconds=int(lab.sum()),attack_rate=float(lab.mean()),attack_intervals=len(intervals(lab))))
 # [통합] 원본 summary 에서 패턴(patterns, rule_count, 창 통계)·검색(retrieval) 키만 뺐다.
 summary=dict(seed=SEED,source_commit=COMMIT,access_date='2026-11-16',fit_rows=cut,calibration_rows=len(x)-cut,constant_fit_features=int(constant.sum()),data=stats,labels=desc,selected=chosen,detection=final,runtime_s=time.perf_counter()-started,python=sys.version.split()[0],numpy=np.__version__,pandas=pd.__version__)
 (out/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2));(out/'data_manifest.json').write_text(json.dumps(manifest,indent=2));print(json.dumps(summary,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
