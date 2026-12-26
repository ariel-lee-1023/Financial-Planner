#!/usr/bin/env python3
"""Validate Financial Planner's established module names using Books-to-Skill-Refs checks.

Usage: python3 fidelity-ledger/validate_existing_layout.py PROJECT --tool-root METATOOL
The unmodified generic profile report is retained. Its one reference-prefix mismatch
is handled explicitly; every actual source module is then checked by the same methods.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys

ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('project',type=Path)
ap.add_argument('--tool-root',type=Path,required=True)
ap.add_argument('--out',type=Path)
a=ap.parse_args(); root=a.project.resolve(); tool=a.tool_root.resolve()
sys.path.insert(0,str(tool/'tools'))
spec=importlib.util.spec_from_file_location('library_validator',tool/'tools/validate_library.py')
v=importlib.util.module_from_spec(spec); sys.modules[spec.name]=v; spec.loader.exec_module(v)
raw=v.validate(root,layout='published-repo')
known='no references/reference-*.md files — a library needs at least one book'
rep=v.Report()
for err in raw.errors:
 if err!=known: rep.error(err)
expected={'basic-economics.md','games-and-information.md','superforecasting.md','corporate-finance.md','die-with-zero.md','financial-planning-process.md','value-of-debt.md','wealth-ladder.md','just-keep-buying.md','synthesis-and-examples.md'}
refs=sorted((root/'references').glob('*.md'))
if {p.name for p in refs}!=expected: rep.error('Unexpected reference inventory')
text=(root/'SKILL.md').read_text()
v.check_master_frontmatter(text,rep,'financial-planner')
v.check_router(text,root,refs,rep)
v.check_master_budget(text,9,0,rep)
for p in refs:
 if p.name!='synthesis-and-examples.md': v.check_reference(p,'study',rep)
 else:
  n=v.estimate_tokens(p.read_text()); rep.facts['synthesis_tokens']=n
  if n>8500: rep.error('Synthesis exceeds reference hard cap')
for name in expected:
 if v.estimate_tokens((root/'references'/name).read_text())>8500: rep.error(name+' exceeds the chosen reference/text cap')
for p in [root/'SKILL.md',root/'README.md',root/'AGENTS.md',*refs]:
 for _,link in v.MD_LINK.findall(p.read_text()):
  if link.startswith(('https://','http://','#','mailto:')): continue
  target=(p.parent/link.split('#')[0]).resolve()
  if not target.is_relative_to(root) or not target.exists(): rep.error(f'Broken or escaping link: {p.name}: {link}')
if 'fidelity-ledger/' in text.split('## Loading depth (host-agent note)',1)[1]: rep.error('Maintainer ledger in runtime routing')
if not (root/'.agents/skills/financial-planner').is_symlink() or (root/'.agents/skills/financial-planner').readlink()!=Path('../..'): rep.error('Invalid discovery alias')
if 'Copyright (c) 2026 Ariel Lee' not in (root/'LICENSE').read_text(): rep.error('Authorship notice differs')
if '**Default language:** Use English' not in text: rep.error('Missing corpus language declaration')
scan={}
for key,target in [('core',root/'SKILL.md'),('references',root/'references')]:
 result=subprocess.run([sys.executable,str(tool/'tools/scan_generated_skill.py'),str(target),'--strict','--json'],text=True,capture_output=True)
 scan[key]={'exit_code':result.returncode,'findings':json.loads(result.stdout)}
 if result.returncode: rep.error('Injection scan failed: '+key)
# Arithmetic checks for authored scenarios and the source's conditional formula.
assert 100000-12000-18000-30000==40000
assert 20000*.03==600 and 20000*.06==1200 and 20000*.01==200
assert abs(.06-.045-.015)<1e-12
assert abs(.5/(1-.5)-1)<1e-12
assert abs((1/(1-.5))**(1/2)-1-(2**.5-1))<1e-12
# Chapter 26 proportional clause, chapter 28 two-state example, chapter 29 benefits.
assert 200000*600000/(.8*1000000)==150000
assert .5*.25+.5*(-.10)==.075
assert 3000*.60==1800 and 120*365*5==219000
assert 5800-15000+4700==-4500
assert abs(1.15*.90*1.10-1.1385)<1e-9
# Wilson, pp. 576–578. The printed total does not reconcile.
assert sum([300,892,316,220,200,110,30,110,310,155,120,40,315,128,120,120])==3486
assert 3168+450-3486==132 and 132+128+120==380 and 9100+1200-24*380==1180
assert sum([92000,16000,4900,3500,5600,1200])==123200
assert 243350-123200==120150 and 243350-117300==126050 and 123200-117300==5900
# Williams, pp. 582–584. Contributions at start, rental receipts assumed at end.
assert round(325000*1.06**15+sum(5000*1.06**t for t in range(1,16)),2)==902244.05
sale=95000*1.05**4
assert round(sale,2)==115473.09
assert round(sum(x/1.07**t for t,x in enumerate([-95000,300,300,400,500+sale])),2)==-5655.76
# Source odds update and planner-created tuition illustration.
assert round(100*23*.2/(23*.2+.95),2)==82.88
assert round(100*.2*.6/(.2*.6+.8*.2))==43 and .2<80/300<3/7 and 4000-3000+80==1080
files=[root/'SKILL.md',*refs]
report={'status':'pass' if not rep.errors else 'fail','generic_profile':{'errors':raw.errors,'warnings':raw.warnings,'facts':raw.facts},'architecture_exception':{'reason':'Existing destination uses descriptive module filenames and a separate synthesis module; preserve its architecture per fold-in instructions.','handled_error':known if known in raw.errors else None,'replacement':'Validate all ten actual routing targets and nine source references explicitly using the unmodified validator methods.'},'native_layout':{'errors':rep.errors,'warnings':rep.warnings,'facts':rep.facts},'injection_scans':scan,'arithmetic':'pass','relative_links':'pass' if not any('link:' in e for e in rep.errors) else 'fail','behavioral_acceptance':'unrun','runtime_sha256':{p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in files},'validator_sha256':hashlib.sha256((tool/'tools/validate_library.py').read_bytes()).hexdigest()}
output=json.dumps(report,indent=2,ensure_ascii=False)+'\n'
if a.out: a.out.write_text(output)
print(output)
sys.exit(0 if not rep.errors else 1)
