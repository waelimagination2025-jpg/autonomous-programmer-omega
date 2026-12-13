from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from .db import init_db, connect, event
from .schemas import ProjectIn, TaskIn, CommandIn
from .engine import confined_root, run_allowlisted, run_tests
from .model import generate_plan
from .config import WORKSPACE_ROOT

app=FastAPI(title="AUTONOMOUS PROGRAMMER Ω",version="0.1.0",description="Local-first, evidence-driven software engineering MVP")
@app.on_event("startup")
def startup(): init_db(); WORKSPACE_ROOT.mkdir(parents=True,exist_ok=True)
@app.get("/",response_class=HTMLResponse)
def dashboard(): return (Path(__file__).parent/"static"/"index.html").read_text(encoding="utf-8")
@app.get("/api/health")
def health(): return {"status":"ok","product":"AUTONOMOUS PROGRAMMER OMEGA","version":"0.1.0"}
@app.get("/api/projects")
def projects():
    with connect() as c: return [dict(x) for x in c.execute("SELECT * FROM projects ORDER BY id DESC")]
@app.post("/api/projects")
def create_project(data:ProjectIn):
    try: root=confined_root(data.root)
    except Exception as e: raise HTTPException(400,str(e))
    try:
        with connect() as c: cur=c.execute("INSERT INTO projects(name,root) VALUES(?,?)",(data.name,str(root))); pid=cur.lastrowid
    except Exception as e: raise HTTPException(409,str(e))
    event("INFO","project_created",{"id":pid,"name":data.name,"root":str(root)})
    return {"id":pid,"name":data.name,"root":str(root)}
@app.get("/api/tasks")
def tasks():
    with connect() as c: return [dict(x) for x in c.execute("SELECT * FROM tasks ORDER BY id DESC")]
@app.post("/api/tasks")
def create_task(data:TaskIn):
    with connect() as c:
        if not c.execute("SELECT id FROM projects WHERE id=?",(data.project_id,)).fetchone(): raise HTTPException(404,"Project not found")
        cur=c.execute("INSERT INTO tasks(project_id,title,description) VALUES(?,?,?)",(data.project_id,data.title,data.description)); tid=cur.lastrowid
    event("INFO","task_created",{"id":tid,"project_id":data.project_id})
    return {"id":tid,"status":"queued"}
@app.post("/api/tasks/{task_id}/plan")
async def plan_task(task_id:int):
    with connect() as c: row=c.execute("SELECT * FROM tasks WHERE id=?",(task_id,)).fetchone()
    if not row: raise HTTPException(404,"Task not found")
    plan=await generate_plan(row["title"],row["description"])
    with connect() as c: c.execute("UPDATE tasks SET plan=?,status='planned' WHERE id=?",(plan,task_id))
    event("INFO","task_planned",{"id":task_id})
    return {"id":task_id,"status":"planned","plan":plan}
@app.post("/api/projects/{project_id}/run-tests")
def tests(project_id:int):
    with connect() as c: row=c.execute("SELECT root FROM projects WHERE id=?",(project_id,)).fetchone()
    if not row: raise HTTPException(404,"Project not found")
    try: result=run_tests(Path(row["root"]))
    except Exception as e: raise HTTPException(400,str(e))
    return result
@app.post("/api/projects/{project_id}/run-command")
def command(project_id:int,data:CommandIn):
    with connect() as c: row=c.execute("SELECT root FROM projects WHERE id=?",(project_id,)).fetchone()
    if not row: raise HTTPException(404,"Project not found")
    try: return run_allowlisted(Path(row["root"]),data.command,data.args)
    except Exception as e: raise HTTPException(400,str(e))
@app.get("/api/events")
def events():
    with connect() as c: return [dict(x) for x in c.execute("SELECT * FROM events ORDER BY id DESC LIMIT 200")]
