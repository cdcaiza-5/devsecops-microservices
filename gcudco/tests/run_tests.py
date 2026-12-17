#!/usr/bin/env python3
"""Offline unit-test runner. Requires Python; optional language runtimes as listed in README."""
import argparse, json, pathlib, subprocess, tempfile, sys, os, collections, shutil
ROOT=pathlib.Path(__file__).resolve().parents[1]; T=ROOT/'tests'
LANGS=['python','javascript','typescript','java','php']
def run(cmd, cwd=ROOT):
    p=subprocess.run([str(x) for x in cmd],cwd=cwd,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    return p.returncode,p.stdout

def execute(lang):
    rec=[r for r in json.loads((T/'manifest.json').read_text()) if r['language']==lang]; td=T/lang
    with tempfile.TemporaryDirectory(prefix='owasp-unit-') as tmp:
        tmp=pathlib.Path(tmp)
        if lang=='python':
            # Single process, independent unittest-style functions; each contains two assertions groups.
            sys.path.insert(0,str(td)); import runpy
            lines=[]
            for x in rec:
                try: runpy.run_path(str(ROOT/x['test']))['test_'+x['id']](); lines.append('PASS '+x['id'])
                except Exception as e: lines.append('FAIL '+x['id']+' '+repr(e))
            return int(any(x.startswith('FAIL') for x in lines)),'\n'.join(lines)
        if lang=='javascript':
            f=tmp/'run.cjs'; f.write_text('\n'.join(p.read_text() for p in [td/'unit_support.js']+[ROOT/x['sample'] for x in rec]+[ROOT/x['test'] for x in rec])); return run(['node',f])
        if lang=='typescript':
            f=tmp/'run.js'; config=tmp/'tsconfig.json'; config.write_text(json.dumps({'compilerOptions':{'target':'ES2020','module':'none','skipLibCheck':True,'outFile':str(f)},'files':[str(td/'unit_support.ts')]+[str(ROOT/x['sample']) for x in rec]+[str(ROOT/x['test']) for x in rec]})); compiler=shutil.which('tsc') or 'tsc'; code,out=run([compiler,'--project',config])
            if code:return code,out
            return run(['node',f])
        if lang=='java':
            argfile=tmp/'javac.args'; argfile.write_text('\n'.join('\"'+str(p).replace('\\','/')+'\"' for p in [*td.glob('*.java'),*[ROOT/x['sample'] for x in rec]])); code,out=run(['javac','-encoding','UTF-8','-d',tmp,'@'+str(argfile)])
            if code:return code,out
            return run(['java','-cp',tmp,'RunTests'])
        if lang=='php':
            f=tmp/'run.php'; paths=[td/'unit_support.php']+[ROOT/x['sample'] for x in rec]+[ROOT/x['test'] for x in rec]; f.write_text('<?php\n'+''.join('require '+json.dumps(str(p))+';\n' for p in paths)+"exit(!empty($GLOBALS['test_failed'])?1:0);\n"); return run(['php',f])

def main():
    p=argparse.ArgumentParser();p.add_argument('--language',choices=LANGS+['all'],default='all');p.add_argument('--report',type=pathlib.Path);p.add_argument('--verbose',action='store_true');args=p.parse_args(); report={}
    for lang in LANGS if args.language=='all' else [args.language]:
        try:code,out=execute(lang)
        except FileNotFoundError as e:code,out=127,str(e)
        ids=collections.defaultdict(list)
        for line in out.splitlines():
            if line.startswith(('PASS ','FAIL ')):
                status,id,*_=line.split(' ',2); ids[id.split(':')[0]].append(status)
        passed=sum(all(s=='PASS' for s in v) for v in ids.values());failed=len(ids)-passed
        report[lang]={'passed':passed,'failed':failed,'not_run':200-len(ids),'exit_code':code,'details':out.splitlines()}
        print(f'{lang}: {passed}/200 passed, {failed} failed, {200-len(ids)} not run')
        if code or args.verbose:print(out)
    if args.report:args.report.write_text(json.dumps(report,indent=2))
    return int(any(v['exit_code'] or v['passed']!=200 for v in report.values()))
if __name__=='__main__':sys.exit(main())
