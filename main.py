from fastapi import FastAPI,HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path
from engine import *
app=FastAPI(title='VALUORA')
@app.get('/api/model')
def model(scenario:str='Base',wacc:float|None=None,g:float|None=None,multiple:float|None=None):
 if scenario not in ['Bear','Base','Bull']:raise HTTPException(400,'Unknown scenario')
 try:return dict(dcf=dcf(scenario,wacc,g,multiple),forecast=forecast(scenario),capital=capital(scenario),history=H,relative=relative(),peers=read('comparable_companies'),sensitivity=sensitivity(),scenarios=[dcf(s) for s in ['Bear','Base','Bull']],validation=validate(),assumptions=next(a for a in A if a['scenario']==scenario))
 except ValueError as e:raise HTTPException(400,str(e))
@app.get('/api/reverse')
def rev(target:float=2000):
 try:return reverse(target)
 except ValueError:raise HTTPException(400,'Target outside margin bracket 5–30%')
app.mount('/',StaticFiles(directory=Path(__file__).resolve().parents[1]/'frontend',html=True),name='frontend')
