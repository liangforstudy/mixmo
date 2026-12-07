#!/usr/bin/env python3
"""splashy.py - kept test for PW-3 Splashy (Water: Now / Splashy).

  THREE_DIR=<node_modules/three> python3 splashy.py pooltoy-water-lab.html

On the toy, the unicorn and the Capsule: Now throws no drops; Splashy throws none while walking or running, some on
a jump, more on a Drop, and on flips; drops stay inside his skin (under 1% of drop-frames more than 1 cm out); every
drop is back in the water within a few seconds; never more than the limit; the drawing runs without errors. That Now
is otherwise unchanged is lab.py's job (Now is the default)."""
import sys,os,json
from playwright.sync_api import sync_playwright
D=os.environ['THREE_DIR'];FILE=os.path.abspath(sys.argv[1]);logs=[];bad=0
def ok(n,c,x=''):
    global bad;bad+=not c;print('  ok  ' if c else '  FAIL',n,x)
RUN="""([sh,mode])=>{LAB.setShape(sh);LAB.S.wsim=mode;LAB.sp.spClear();for(let i=0;i<200;i++)LAB.step(4);const P=LAB.sp.SP,out={};
 const sc=(name,act,fr)=>{act();const m0=P.made;let mx=0,o=0,df=0;for(let f=0;f<fr;f++){LAB.step(4);if(f%30===0)LAB.draw();mx=Math.max(mx,P.n);df+=P.n;
   for(let i=0;i<P.n;i++)if(LAB.pw.pwSd(P.p[i*3],P.p[i*3+1],P.p[i*3+2])<-1)o++}out[name]={made:P.made-m0,most:mx,left:P.n,out:o,df}};
 sc('walk',()=>LAB.setSpeed(62),120);sc('run',()=>LAB.setSpeed(175),120);sc('stop',()=>LAB.setSpeed(0),300);
 sc('jump',()=>LAB.jump(1),300);sc('drop',()=>LAB.drop(),400);sc('flip',()=>LAB.flip(),300);sc('flipback',()=>LAB.flip(),400);let w=0;while(P.n&&w<900){LAB.step(4);w++}out.settle={made:0,most:0,left:P.n,out:0,df:0,frames:w};return out}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':393,'height':760})
    pg.on('console',lambda m:logs.append(m.text[:800]) if m.type=='error' else None);pg.on('pageerror',lambda e:logs.append(str(e)))
    pg.route('**/three@0.170.0/**',lambda r:r.fulfill(path=D+'/build/three.module.js',content_type='text/javascript',headers={'access-control-allow-origin':'*'}))
    pg.add_init_script("window.requestAnimationFrame=()=>0")
    pg.goto('file://'+FILE);pg.wait_for_function('window.LAB&&LAB.R3.ok',polling=200)
    ok('Now is the default',pg.evaluate("LAB.S.wsim")=='now')
    for sh in ['toy','unicorn','capsule']:
        r=pg.evaluate(RUN,[sh,'now']);ok(sh+', Now: no drops',all(v['made']==0 for v in r.values()))
        r=pg.evaluate(RUN,[sh,'splashy']);print('  ',sh,json.dumps({k:(v['made'],v['left']) for k,v in r.items()}))
        ok(sh+': none walking or running',r['walk']['made']+r['run']['made']+r['stop']['made']==0)
        ok(sh+': a jump splashes, a Drop more',20<=r['jump']['made']<r['drop']['made'],(r['jump']['made'],r['drop']['made']))
        ok(sh+': flips splash',r['flip']['made']>0 and r['flipback']['made']>0)
        o=sum(v['out'] for v in r.values());df=sum(v['df'] for v in r.values())
        ok(sh+': drops stay inside him',o<=0.01*max(1,df),(o,df))
        ok(sh+': all back in the water once he is still',r['settle']['left']==0,r['settle'])
        ok(sh+': never more than the limit',max(v['most'] for v in r.values())<=pg.evaluate("LAB.sp.SPC.MAX"))
    pg.evaluate("LAB.S.wsim='now'")
    ok('no errors',not logs,logs[:3])
    print(bad,'failures');b.close()
sys.exit(bad>0)
