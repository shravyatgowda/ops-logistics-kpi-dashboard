import sqlite3,glob,os,pandas as pd,matplotlib;matplotlib.use("Agg")
import matplotlib.pyplot as plt
os.makedirs("output",exist_ok=True); db=sqlite3.connect(":memory:")
for f in glob.glob("data/*.csv"): pd.read_csv(f).to_sql(os.path.basename(f)[:-4],db,index=False)
rules=[s.strip() for s in open("src/rules.sql").read().split(";") if s.strip()]
res=pd.concat([pd.read_sql(q,db) for q in rules]); res.to_csv("output/issues.csv",index=False)
s=res.groupby("rule").size(); s.to_csv("output/summary.csv",header=["rows"])
s.plot.barh(title="Rows flagged by rule"); plt.tight_layout(); plt.savefig("output/issues_by_rule.png")
print(s.to_string()); print("total flags",len(res))
k=pd.read_sql("SELECT zone,COUNT(*) orders,ROUND(AVG(status='Delayed')*100,2) delayed_pct FROM (SELECT DISTINCT * FROM orders) GROUP BY zone",db); k.to_csv("output/zone_kpis.csv",index=False)
