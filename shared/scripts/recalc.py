"""Recalculate a workbook with LibreOffice and store the computed values in it. Returns error list."""
import subprocess, sys, tempfile, shutil, os
from pathlib import Path
from openpyxl import load_workbook
def recalc(path):
    path=Path(path).resolve()
    with tempfile.TemporaryDirectory() as d:
        p=subprocess.run(['soffice',f'-env:UserInstallation=file://{d}/profile','--headless','--calc','--convert-to','xlsx:Calc MS Excel 2007 XML','--outdir',d+'/out',str(path)],capture_output=True,text=True,timeout=170)
        f=Path(d)/'out'/path.name
        if not f.exists(): raise RuntimeError(p.stderr+p.stdout)
        shutil.copy(f,path)
    wb=load_workbook(path,data_only=True); err=[]; n=0
    for ws in wb:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value,str) and c.value.startswith('#') and len(c.value)<9 and c.value.rstrip('!?').isupper() or (isinstance(c.value,str) and c.value in('#DIV/0!','#N/A','#VALUE!','#REF!','#NAME?','#NUM!')): err.append(f'{ws.title}!{c.coordinate}={c.value}')
    return err
if __name__=='__main__':
    e=recalc(sys.argv[1]); print('errors:',len(e),e[:20])
