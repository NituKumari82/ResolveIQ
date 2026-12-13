from fastapi import FastAPI, HTTPException, Header, Depends
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
import os, threading, pathlib, engine
from contextlib import asynccontextmanager
import asyncio
LOCK=threading.RLock()
ROLES={os.getenv('REQUESTER_TOKEN','demo-requester'):'requester',os.getenv('REVIEWER_TOKEN','demo-reviewer'):'reviewer',os.getenv('ENGINEER_TOKEN','demo-engineer'):'engineer'}

def followups():
    from datetime import datetime, timezone
    with LOCK:
        for s in engine.all_cases():
            if s['status'] in {'closed','duplicate'}: continue
            recent=s['followups'][-1]['at'] if s['followups'] else s['updated']
            if (datetime.now(timezone.utc)-datetime.fromisoformat(recent)).total_seconds()>=int(os.getenv('FOLLOWUP_SECONDS','86400')):
                engine.action(s,'followup','scheduler'); engine.save(s)
@asynccontextmanager
async def lifespan(app):
    async def loop():
        while True:
            await asyncio.sleep(30)
            await asyncio.to_thread(followups)
    task=asyncio.create_task(loop())
    try: yield
    finally: task.cancel()
app=FastAPI(title='ResolveIQ',lifespan=lifespan)

def role(authorization:str=Header(default='')):
    r=ROLES.get(authorization.removeprefix('Bearer '))
    if not r: raise HTTPException(401,'Invalid bearer token')
    return r
class New(BaseModel):
    text:str=Field(min_length=3,max_length=3000)
    inject_failure:bool=False
class Message(BaseModel):
    text:str=Field(min_length=1,max_length=3000)
class Action(BaseModel):
    op:str
    value:str|None=None
@app.get('/')
def home(): return FileResponse(pathlib.Path(__file__).parent/'static/index.html')
@app.get('/health')
def health(): return {'status':'ok','planner':'llm configured' if os.getenv('OPENAI_API_KEY') else 'local fallback'}
@app.get('/api/cases')
def list_cases(r=Depends(role)):
    with LOCK: return engine.all_cases()
@app.post('/api/cases')
def new(body:New,r=Depends(role)):
    with LOCK: return engine.create(body.text.strip(),body.inject_failure,r)
@app.get('/api/cases/{cid}')
def get(cid:str,r=Depends(role)):
    try: return engine.load(cid)
    except KeyError: raise HTTPException(404,'Case not found')
@app.post('/api/cases/{cid}/messages')
def message(cid:str,body:Message,r=Depends(role)):
    with LOCK:
        s=get(cid,r)
        try: engine.advance(s,body.text.strip(),r); engine.save(s); return s
        except ValueError as e: raise HTTPException(409,str(e))
@app.post('/api/cases/{cid}/actions')
def act(cid:str,body:Action,r=Depends(role)):
    permissions={'reviewer':{'approve','reject','resolve_conflict','followup'},'engineer':{'delivered','followup'},'requester':{'verify','reopen','followup'}}
    if body.op not in permissions[r]: raise HTTPException(403,'Role cannot perform this action')
    with LOCK:
        s=get(cid,r)
        try: engine.action(s,body.op,r,body.value); engine.save(s); return s
        except ValueError as e: raise HTTPException(409,str(e))

@app.get('/sandbox/collection/summary')
def sandbox_collection(r=Depends(role)):
    return engine.service.collection_summary()
@app.get('/sandbox/calls/check')
def sandbox_calls(local:str='19:15',r=Depends(role)):
    try: return engine.service.call(local)
    except ValueError: raise HTTPException(400,'Use HH:MM time')

@app.get('/api/cases/{cid}/patch')
def patch(cid:str,r=Depends(role)):
    from fastapi.responses import PlainTextResponse
    s=get(cid,r); p=s.get('proposal') or {}
    if p.get('kind')!='sandbox_pull_request': raise HTTPException(404,'No validated patch')
    return PlainTextResponse(p['diff'],headers={'Content-Disposition':f'attachment; filename="resolveiq-{cid}.patch"'})
