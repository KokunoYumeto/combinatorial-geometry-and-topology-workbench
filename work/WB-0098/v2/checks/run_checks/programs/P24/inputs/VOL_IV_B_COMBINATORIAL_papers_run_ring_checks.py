#!/usr/bin/env python3
"""Reproduce the three ring audits in an otherwise empty temporary directory.
The directory receives only the three delivered programs; no archive files,
installed symbolic packages, or hidden expected-output files are used.
"""
import hashlib,json,subprocess,sys,tempfile,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
CASES=[
 ('VOL_IV_B_COMBINATORIAL_papers_adjoint_supports.py','ADJOINT_SUPPORT_TESTS.json'),
 ('VOL_IV_B_COMBINATORIAL_papers_integral_models.py','INTEGRAL_MODEL_TESTS.json'),
 ('VOL_IV_B_COMBINATORIAL_papers_polygon_functor.py','POLYGON_FUNCTOR_TESTS.json')]
def without_timings(x):
 if isinstance(x,dict):return {k:without_timings(v) for k,v in x.items() if k!='seconds'}
 if isinstance(x,list):return [without_timings(v) for v in x]
 return x
def main():
 rows=[]
 with tempfile.TemporaryDirectory(prefix='ring_audit_') as directory:
  clean=Path(directory)
  for program,_ in CASES:(clean/program).write_bytes((HERE/program).read_bytes())
  for program,output in CASES:
   started=time.monotonic()
   result=subprocess.run([sys.executable,str(clean/program),'--output',str(clean/output)],cwd=clean,text=True,capture_output=True,timeout=120)
   if result.returncode:raise RuntimeError(program+'\n'+result.stderr)
   data=json.loads((clean/output).read_text());expected=json.loads((HERE/output).read_text())
   assert data['status']=='PASS'
   assert without_timings(data)==without_timings(expected),program
   rows.append({'program':program,'program_sha256':hashlib.sha256((clean/program).read_bytes()).hexdigest(),'status':'PASS','exit_code':result.returncode,'output_equal_except_timings':True,'output_sha256':hashlib.sha256((clean/output).read_bytes()).hexdigest(),'seconds':round(time.monotonic()-started,3)})
 out={'status':'PASS','environment':'otherwise empty temporary working directory containing only delivered programs and their newly generated output','python':sys.version,'cases':rows}
 (HERE/'CLEAN_ROOM_TESTS.json').write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
