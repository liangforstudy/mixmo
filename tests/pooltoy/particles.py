#!/usr/bin/env python3
"""particles.py - kept test for the lab's Particle water test (lab only, not in Mixmo).

  THREE_DIR=<node_modules/three> python3 particles.py pooltoy-water-lab.html

1. Both methods (processor, graphics chip) on the unicorn: nobody outside the skin, no broken numbers, and the water
   standing as high as the normal water does. 2. The iPhone test itself on a made-up clock: the right numbers, the heat
   test stepping down, the normal water back afterwards. About 5 minutes (software drawing)."""
import sys,os
from playwright.sync_api import sync_playwright
D=os.environ['THREE_DIR'];FILE=os.path.abspath(sys.argv[1]);logs=[];bad=0
def ok(n,c,x=''):
    global bad;bad+=not c;print('  ok  ' if c else '  FAIL',n,x)
STAT="""()=>{const L=LAB.pw,P=L.PW;let a=P.p;if(P.kind==='gpu'){const g=P.g,t=g.part[g.cur],w=t.width,h=t.height;a=new Float32Array(w*h*4);LAB.R3.rd.readRenderTargetPixels(t,0,0,w,h,a)}
let out=0,bad=0,m=[0,0,0],ys=[];for(let i=0;i<P.N;i++){const x=a[i*4],y=a[i*4+1],z=a[i*4+2];if(!isFinite(x+y+z)){bad++;continue}if(L.pwSd(x,y,z)<-1)out++;m[0]+=x/P.N;m[1]+=y/P.N;m[2]+=z/P.N;ys.push(y+P.O[1])}ys.sort((a,b)=>a-b);
return {N:P.N,h:P.h,n:P.n,V:P.V,rho:P.rho,out,bad,m:m.map(v=>+v.toFixed(1)),y5:ys[ys.length*.05|0],y50:ys[ys.length>>1],y95:ys[ys.length*.95|0],ms:P.ms,level:LAB.CO[0].c}}"""

with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':393,'height':760})
    pg.on('console',lambda m:logs.append(m.text[:800]) if m.type=='error' else None);pg.on('pageerror',lambda e:logs.append(str(e)))
    pg.route('**/three@0.170.0/**',lambda r:r.fulfill(path=D+'/build/three.module.js',content_type='text/javascript',headers={'access-control-allow-origin':'*'}))
    pg.add_init_script("window.requestAnimationFrame=()=>0")   # the page's own loop is off: the test drives it
    pg.goto('file://'+FILE);pg.wait_for_function('window.LAB&&LAB.R3.ok',polling=200)
    pg.evaluate("LAB.setShape('unicorn');for(let i=0;i<90;i++)LAB.step(4);LAB.draw()")
    vis="()=>{let n=0;LAB.R3.sc.traverse(o=>{if(o.material&&o.material.uniforms&&o.material.uniforms.uWA&&o.visible)n++});return n}"
    v0=pg.evaluate(vis)
    for k in ['cpu','gpu']:
        pg.evaluate("k=>LAB.pw.pwStart(k,4000)",k)
        for what,js in [('standing',''),('jump, run, stop, spin','LAB.jump(1)')]:
            pg.evaluate("js=>{eval(js);for(let i=0;i<150;i++){if(js&&i===50)LAB.setSpeed(175);if(js&&i===90){LAB.setSpeed(0);LAB.B.spin=true}LAB.step(4);LAB.pw.pwTick(1/60)}LAB.B.spin=false}",js)
            r=pg.evaluate(STAT);ok(k+', '+what+': all inside him',r['out']==0 and r['bad']==0,(r['out'],r['bad']))
            if not js:ok(k+': the water line',abs(r['y95']-r['level'])<2,(round(r['y95'],1),round(r['level'],1)))
    pg.evaluate("""()=>{let t=1000;performance.now=()=>t;window.many=n=>{for(let i=0;i<n&&LAB.pw.PT.run;i++){const P=LAB.pw.PW,R=LAB.pw.PT.run;let d=16.67;
      if(P.on){const a=P.kind==='gpu'?3000:2000;d=P.N<=a?16.67:P.N<=a+2000?30:60;if(R.phase==='heat'&&t-R.t0>6000&&P.N>2400)d=20}t+=d;LAB.step(4);LAB.draw()}return !!LAB.pw.PT.run};
      LAB.pw.pwTestStart({warm:100,dur:300,levels:[1000,2000,3000,4000,5000,7500],heat:16})}""")
    while pg.evaluate("many(40)"):pass
    t=pg.input_value('#pwText');ok('the best numbers','Graphics chip: 60 fps 3,000, 30 fps 5,000' in t and 'Processor: 60 fps 2,000, 30 fps 4,000' in t)
    ok('heat test steps down','started 3,000, ended 2,400' in t);ok('normal water back',pg.evaluate(vis)==v0);ok('no errors',not logs and 'Problem' not in t,logs[:2])
    # one switch: Now / Splashy / Real
    st="()=>[LAB.pw.PW.on,LAB.S.wsim,[...document.querySelectorAll('#wsimSeg .on')].map(b=>b.dataset.v).join(),document.querySelector('#wReal').hidden]"
    cl=lambda v:pg.evaluate("v=>{document.querySelector('#wsimSeg [data-v='+v+']').click();LAB.step(4);LAB.draw()}",v)
    for v,want in [('real',[True,'now','real',False]),('splashy',[False,'splashy','splashy',True]),('real',[True,'splashy','real',False]),('now',[False,'now','now',True])]:
        cl(v);r=pg.evaluate(st);ok('switch to '+v,r==want,r)
    ok('normal water back after Real',pg.evaluate(vis)==v0)
    cl('real');pg.evaluate("LAB.setShape('flamingo');for(let i=0;i<3;i++){LAB.step(4);LAB.draw()}");ok('another body: Real goes on in it',pg.evaluate("LAB.pw.PW.on&&LAB.pw.PW.shape")=='flamingo')
    ok('no errors from the switch',not logs,logs[:2])
    print(t) if bad else None;print(bad,'failures');b.close()
sys.exit(bad>0)
