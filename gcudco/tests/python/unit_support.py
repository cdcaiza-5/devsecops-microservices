import contextlib, io, runpy
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
class Mock:
    def __init__(self, mode): self.mode=mode; self.calls=[]
    def __getattr__(self, method):
        def invoke(*args):
            self.calls.append(["query" if method=="execute" else method,list(args)])
            if self.mode=="throw": raise RuntimeError("fixture-error")
            return {"null":None,"alternate":"fixture-alternate"}.get(self.mode,"fixture-ok")
        return invoke

def check_case(path, name, dep, args, calls, result, log, exc, mode):
    mock=Mock(mode); buf=io.StringIO(); actual=None; raised=False
    fn=runpy.run_path(str(ROOT/path))[name]
    try:
        with contextlib.redirect_stdout(buf): actual=fn(*([mock] if dep else []),*args)
    except Exception: raised=True
    assert raised==exc, (name,"exception",raised,exc)
    assert mock.calls==calls, (name,"calls",mock.calls,calls)
    assert (buf.getvalue()==log+"\n" if log is not None else not buf.getvalue()), (name,"log",buf.getvalue(),log)
    assert (isinstance(actual,int) and 100000<=actual<=999999) if result=="@range" else actual==result, (name,"result",actual,result)
