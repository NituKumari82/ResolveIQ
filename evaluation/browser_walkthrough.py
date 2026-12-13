import os,sys,tempfile,subprocess,time,pathlib,urllib.request
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).resolve().parents[1]; out=pathlib.Path(os.getenv('DEMO_FRAMES','demo_frames')); out.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as d:
 env=dict(os.environ,RESOLVEIQ_DB=d+'/demo.sqlite');env.pop('OPENAI_API_KEY',None)
 sys.path.insert(0,str(root));os.environ['RESOLVEIQ_DB']=d+'/demo.sqlite';os.environ.pop('OPENAI_API_KEY',None)
 from app import app
 from fastapi.testclient import TestClient
 client=TestClient(app)
 with sync_playwright() as p:
   browser=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or None,headless=True,args=['--no-sandbox']); page=browser.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1)
   errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   def bridge(path,opts):
    opts=opts or {};r=client.request(opts.get('method','GET'),path,headers=opts.get('headers',{}),content=opts.get('body'));return {'ok':r.is_success,'data':r.json()}
   page.expose_function('backend',bridge)
   html=(root/'static/index.html').read_text();html=html.replace('<script>','<script>window.fetch=async(path,opts)=>{let r=await window.backend(path,opts||{});return {ok:r.ok,json:async()=>r.data}};</script><script>',1)
   page.set_content(html);page.wait_for_timeout(300)
   def shot(i,caption,loc=None):
    if loc:page.locator(loc).scroll_into_view_if_needed()
    else:page.evaluate('window.scrollTo(0,0)')
    page.evaluate('''c=>{let e=document.getElementById('videoCaption');if(!e){e=document.createElement('div');e.id='videoCaption';e.style='position:fixed;bottom:0;left:0;right:0;background:#15253b;color:white;font:600 22px system-ui;padding:18px 26px;z-index:9999';document.body.append(e)}e.textContent=c}''',caption)
    page.screenshot(path=str(out/f'{i:02}.png'))
   def new(text,fail=False):
    page.locator('#newText').fill(text);page.locator('#failure').set_checked(fail);page.locator('#create').click();page.wait_for_function('document.getElementById("title").textContent === '+repr(text));page.wait_for_timeout(200)
   def send(text,status):
    page.locator('#message').fill(text);page.locator('#send').click();page.wait_for_function('document.getElementById("meta").textContent.includes('+repr(status)+') && document.getElementById("message").value === ""');page.wait_for_timeout(150)
   def open_details(selector):
    page.locator(selector).evaluate('(e)=>e.open=true')
   shot(0,'ResolveIQ | Evidence-first AI agent: actual local application')
   new('The collection dashboard is showing incorrect numbers.');shot(1,'1 / Ambiguous bug: first collect scope, not a ticket')
   send('scope: today, all agents','awaiting_approval');open_details('#proposal details');shot(2,'SQL reproduces 800 vs 1000; isolated candidate passes tests','#evidence details:nth-child(4)')
   page.locator('#role').select_option('reviewer');page.get_by_role('button',name='Approve',exact=True).click();page.wait_for_function('document.getElementById("meta").textContent.includes("awaiting_verification")');shot(3,'Reviewer approves; fresh tests run before verification','#reply')
   page.locator('#role').select_option('requester');page.get_by_role('button',name='Resolved',exact=True).click();page.wait_for_function('document.getElementById("meta").textContent.includes("closed")')
   new('We need AI to improve agent productivity.');send('problem: manual notes take time; users: call agents; baseline: 5 minutes per call; target: 3 minutes per call','awaiting_approval');open_details('#prd details');shot(4,'2 / Product requirement: stakeholder metric and versioned PRD','#prd')
   page.locator('#role').select_option('reviewer');send('target: 1 minute per call','conflict');open_details('#conflicts details');shot(5,'4 / Conflict: original target preserved until reviewer decides','#conflicts')
   page.get_by_role('button',name='Accept proposed',exact=True).click();page.wait_for_function('document.getElementById("meta").textContent.includes("awaiting_approval")');open_details('#prd details');shot(6,'Explicit conflict resolution creates PRD version 2','#prd')
   page.locator('#role').select_option('requester');new('The system is not allowing agents to call customers after 7 PM. Please fix this.');send('scope: India agents','awaiting_approval');shot(7,'3 / Bug reclassified as operational: active policy and 403 evidence','#decisions')
   new('The collection dashboard is showing incorrect numbers.',True);send('scope: today','escalated');open_details('#ticket details');shot(8,'5 / Two failed repair attempts: escalation, no unsafe change','#ticket')
   assert not errors,errors; assert page.locator('#error').inner_text()=='';browser.close()
print('Browser walkthrough passed all five scenarios; screenshots:',len(list(out.glob('*.png'))))
