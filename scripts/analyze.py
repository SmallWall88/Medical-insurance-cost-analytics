import argparse,json
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def save(output):
    plt.tight_layout(); plt.savefig(output/"analysis.png",dpi=150); plt.close()
def analyze(d):
    d=d[['age','smoker','charges']].copy(); d.charges=pd.to_numeric(d.charges,errors='raise'); d.age=pd.to_numeric(d.age,errors='raise')
    if d.isna().any().any() or (d.charges<0).any() or not d.smoker.isin(['yes','no']).all(): raise ValueError('invalid records')
    return {'rows':len(d),'overall_median_charge':round(float(d.charges.median()),2),'by_smoking_status':d.groupby('smoker').charges.agg(['count','mean','median']).round(2).to_dict('index'),'age_charge_correlation':round(float(d.age.corr(d.charges)),4)}
def plot(s,output):
    pd.Series({k:v['median'] for k,v in s['by_smoking_status'].items()}).plot.bar(color='#287b8e',title='Median recorded charge by smoking status')
    plt.ylabel('Charge (source units)');plt.xticks(rotation=0);save(output)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--input",default="data/insurance.csv");p.add_argument("--output",default="outputs");a=p.parse_args()
    out=Path(a.output);out.mkdir(parents=True,exist_ok=True)
    result=analyze(pd.read_csv(a.input))
    (out/"summary.json").write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding="utf-8")
    plot(result,out)
    print(json.dumps(result,indent=2))
