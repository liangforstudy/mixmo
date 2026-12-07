#!/usr/bin/env python3
"""pw2.py - kept test for PW-2's 1-minute test ("Find the 40 fps cost"), lab only.

  THREE_DIR=<node_modules/three> python3 pw2.py pooltoy-water-lab.html

Runs the test on a made-up clock where only the inside picture costs frames, and checks: every step reported, the
verdict names that part, every switch put back afterwards, the normal water back, no errors."""
import sys,os
from playwright.sync_api import sync_playwright
D=os.environ['THREE_DIR'];FILE=os.path.abspath(sys.argv[1]);logs=[];bad=0
def ok(n,c,x=''):
    global bad;bad+=not c;print('  ok  ' if c else '  FAIL',n,x)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':393,'height':760})
    pg.on('console',lambda m:logs.append(m.text[:800]) if m.type=='error' else None);pg.on('pageerror',lambda e:logs.append(str(e)))
    pg.route('**/three@0.170.0/**',lambda r:r.fulfill(path=D+'/build/three.module.js',content_type='text/javascript',headers={'access-control-allow-origin':'*'}))
    pg.add_init_script("window.requestAnimationFrame=()=>0")
    pg.goto('file://'+FILE);pg.wait_for_function('window.LAB&&LAB.R3.ok',polling=200)
    vis="()=>{let n=0;LAB.R3.sc.traverse(o=>{if(o.material&&o.material.uniforms&&o.material.uniforms.uWA&&o.visible)n++});return n}"
    pg.evaluate("LAB.setShape('unicorn');for(let i=0;i<30;i++)LAB.step(4);LAB.draw()");v0=pg.evaluate(vis)
    x0=pg.evaluate("JSON.stringify([LAB.pw.PWX,LAB.pw.PWC])")
    # made-up clock: 25 ms a frame while the inside picture is made, else 16.67
    pg.evaluate("""()=>{let t=1000;performance.now=()=>t;window.many=n=>{for(let i=0;i<n&&LAB.pw.PF.run;i++){const P=LAB.pw.PW,X=LAB.pw.PWX;
      t+=P.on&&X.inside?25:16.67;LAB.step(4);LAB.draw()}return !!LAB.pw.PF.run};LAB.pw.pwFixStart({warm:100,dur:300})}""")
    while pg.evaluate("many(40)"):pass
    t=pg.input_value('#pwText');print(t)
    ok('13 steps',all((c+'. ') in t for c in 'ABCDEFGHIJKLM'))
    ok('A at 60, B at 40','A. No particles: 60 fps' in t and 'B. All on (1,000, graphics chip): 40 fps' in t)
    ok('verdict names the inside picture','- C (No inside picture each frame): +20 fps, back to full speed' in t)
    ok('switches put back',pg.evaluate("JSON.stringify([LAB.pw.PWX,LAB.pw.PWC])")==x0)
    ok('normal water back',pg.evaluate(vis)==v0)
    # every step's switches actually draw without errors (depth-less picture, quarter size)
    pg.evaluate("()=>{LAB.pw.pwStart('gpu',1000);for(const o of [{depth:0},{res:2},{blur:0},{comp:0},{draw:0}]){Object.assign(LAB.pw.PWX,o);for(let i=0;i<5;i++){LAB.step(4);LAB.draw()}}Object.assign(LAB.pw.PWX,{depth:1,res:1,blur:1,comp:1,draw:1});LAB.pw.pwStop()}")
    # the inside picture, made a slice a frame and not at all while nothing moves: once he holds still it is exactly the
    # picture made whole, and after that it is not made again
    r=pg.evaluate("""()=>{const L=LAB.pw,P=L.PW;L.pwStart('cpu',1000);const acts=[()=>LAB.setSpeed(175),()=>LAB.setSpeed(0),()=>LAB.jump(1),()=>{LAB.B.spin=true},()=>{LAB.B.spin=false;LAB.turn(1)}];
      const full=()=>{const keep=[P.sd.slice(),P.bq,P.slab];P.bq=null;L.pwInside(false);const w=P.sd.slice();P.sd.set(keep[0]);P.bq=keep[1];P.slab=keep[2];return w};
      let worst=0,out=[];for(let f=0;f<200;f++){if(f%40===0)acts[f/40|0]();LAB.step(4);L.pwFrame(1/60);L.pwInside(false);
        if(f%50===49){for(let i=0;i<2*L.PWC.SLABS+1;i++)L.pwInside(false);const w=full();let d=0;for(let i=0;i<w.length;i++)d=Math.max(d,Math.abs(w[i]-P.sd[i]));out.push(d);let again=0;for(let i=0;i<5;i++)again+=L.pwInside(false)?1:0;out.push(again)}}
      LAB.B.spin=false;L.pwStop();return out}""")
    print('  held still after moves: [difference to whole, made again] x4 =',r)
    ok('held still: same as the picture made whole',all(r[i]==0 for i in range(0,len(r),2)))
    ok('held still: not made again',all(r[i]==0 for i in range(1,len(r),2)))
    ok('no errors',not logs,logs[:3])
    print(bad,'failures');b.close()
sys.exit(bad>0)
