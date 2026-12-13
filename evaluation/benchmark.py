"""Small transparent intent benchmark; optional live provider via env variables."""
import sys,pathlib,json,time,os,statistics
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]))
import engine
CASES=[
 ('The collection dashboard is showing incorrect numbers.','bug'),
 ('Customers are not receiving WhatsApp messages.','bug'),
 ('The dialer is very slow.','bug'),
 ('Export fails when clicking download.','bug'),
 ('The reports page returns a blank screen.','bug'),
 ('We need an option to download reports.','feature'),
 ('Add a new payment reconciliation page.','feature'),
 ('Can managers schedule weekly exports?','feature'),
 ('We need AI to improve agent productivity.','enhancement'),
 ('Improve the speed of the existing reports page.','enhancement'),
 ('Enhance search filters on the customer page.','enhancement'),
 ('Make existing reports easier to navigate.','enhancement'),
 ('Change notification settings for supervisors.','operational'),
 ('The permission configuration needs an update.','operational'),
 ('Enable outbound calls for the newly approved region.','operational'),
 ('Something seems off.','unknown'),
 ('Please help with the system.','unknown'),
]
def main():
 rows=[]
 for text,expected in CASES:
  s={'title':text,'classification':'unknown','topic':'general','facts':{},'pending_field':None,'audit':[]};start=time.monotonic();p=engine.plan(s,text);rows.append({'text':text,'expected':expected,'actual':p['type'],'correct':p['type']==expected,'ms':round((time.monotonic()-start)*1000,2),'planner':s['audit'][-1]['detail']})
 labels=sorted(set(r['expected'] for r in rows));f1={}
 for label in labels:
  tp=sum(r['expected']==r['actual']==label for r in rows);fp=sum(r['actual']==label and r['expected']!=label for r in rows);fn=sum(r['actual']!=label and r['expected']==label for r in rows);f1[label]=round(2*tp/(2*tp+fp+fn),3) if 2*tp+fp+fn else 0
 print(json.dumps({'mode':'configured provider (check per-item planner)' if os.getenv('OPENAI_API_KEY') else 'local heuristic','examples':len(rows),'accuracy':sum(r['correct'] for r in rows)/len(rows),'macro_f1':round(statistics.mean(f1.values()),3),'per_class_f1':f1,'p50_ms':statistics.median(r['ms'] for r in rows),'results':rows},indent=2))
if __name__=='__main__':main()
