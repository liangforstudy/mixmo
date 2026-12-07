#!/usr/bin/env python3
"""floats.py - the unicorn and flamingo floats live in Mixmo. usage: floats.py Mixmo.html outdir  (THREE_DIR as pt_mixmo.py)"""
import asyncio,sys,os
MIXF,OUTD=sys.argv[1],sys.argv[2];sys.argv=['x','-','-','/tmp']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'shots.py')).read().split('async def main')[0])
fails=[]
def check(ok,w): print(('  ok   ' if ok else '  FAIL ')+w); (None if ok else fails.append(w))
async def main():
    async with async_playwright() as pw:
        b,pg,errs=await page(pw,MIXF,"",stop=False)
        await pg.wait_for_function("typeof R3!=='undefined'&&R3.ok",timeout=120000,polling=250)
        for k in ('unicorn','flamingo'):
            await pg.select_option('#charSel','pooltoy_'+k); await pg.wait_for_timeout(1500)
            r=await pg.evaluate("()=>({s:PTH.L.S.shape,v:$('charSel').value,on:PTH.on,p:prims.length})")
            check(r=={'s':k,'v':'pooltoy_'+k,'on':True,'p':0},k+": chosen from the menu, alone in the view %s"%r)
            await pg.locator('#view').screenshot(path=os.path.join(OUTD,'float_%s.png'%k))
            r=await pg.evaluate("""()=>{const L=PTH.L,o={},run=n=>{for(let i=0;i<n;i++)L.step(4)},w0=L.amounts().water;
              for(const f of ['smooth','grass','rocks'])for(const v of [62,175]){L.S.floor=f;L.setSpeed(v);run(120);const x=L.B.x,z=L.B.z;run(300);o[f+v]=Math.hypot(L.B.x-x,L.B.z-z)/5}
              L.S.floor='smooth';L.setSpeed(175);run(150);L.setSpeed(0);const x=L.B.x,z=L.B.z;let n=0;while(L.B.speed>0&&n<999){L.step(4);n++}o.glide=Math.hypot(L.B.x-x,L.B.z-z);
              L.drop();run(400);o.vm=L.B.vm;L.flip();run(200);o.flip=[L.B.up,L.B.pitch,L.B.vm];
              o.lost=Math.abs(L.amounts().water-w0)/w0;TER.type='bumpy';L.setSpeed(175);run(300);o.gy=L.B.gy;o.nan=!isFinite(L.B.x+L.B.gy+L.FP.nb);TER.type='flat';L.setSpeed(0);run(120);return o}""")
            check(r['smooth175']>r['grass175']>r['rocks175']>20 and r['smooth62']>r['grass62']>r['rocks62']>5,k+": run %.0f / %.0f / %.0f, walk %.0f / %.0f / %.0f cm/s on smooth / grass / rocks"%tuple(r[f+v] for v in ('175','62') for f in ('smooth','grass','rocks')))
            check(r['glide']>40,k+": let go at a run, glides %.0f cm"%r['glide'])
            check(r['vm']=='ground' and r['flip']==[False,0,'ground'],k+": a big drop and a somersault both end on his belly")
            check(r['lost']<1e-6 and not r['nan'],k+": no water lost; hills are fine (height %.1f)"%r['gy'])
            r=await pg.evaluate("""()=>{const L=PTH.L,f=L.S.fill,run=n=>{for(let i=0;i<n;i++)L.step(4)},o={};run(60);o.dry=L.CO[7].V+L.CO[8].V;L.S.fill=1;run(60);const a=L.amounts().parts;o.full=[a[7].water/a[7].room,a[8].water/a[8].room];
              L.S.fill=0.8;run(60);L.B.roll=0;const w=L.amounts().water;L.flip();let mx=0,mn=9e9;for(let i=0;i<200;i++){L.step(4);const v=L.CO[7].V;mx=Math.max(mx,v);mn=Math.min(mn,v)}o.flow=mx-mn;o.lost=Math.abs(L.amounts().water-w);L.S.fill=0;run(60);L.S.fill=f;run(120);return o}""")
            check(min(r['full'])>0.9 and r['flow']>1 and r['lost']<1e-3,k+": the handles fill, and water runs in and out of them (%s)"%r)
            seen=await pg.evaluate("async()=>{const s=new Set(),t=performance.now();PTH.L.EY.t=0;while(performance.now()-t<9000){s.add(PTH.L.EY.now);await new Promise(r=>setTimeout(r,15))}return [...s]}")
            check(0 in seen and (2 in seen or 1 in seen),k+": blinks %s"%seen)
        r=await pg.evaluate("""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),L=PTH.L,o={},B=v=>document.querySelector('#ptPanel #pt_eyeSeg button[data-v="'+v+'"]');
          B('half').click();await w(300);const s=new Set();for(let i=0;i<60;i++){s.add(L.EY.now);await w(60)}o.tired=[...s].sort().join();
          B('dizzy').click();await w(300);const a=L.EY.dz;await w(1000);o.slow=L.EY.dz-a;const q=[...document.querySelectorAll('#ptPanel #pt_slEyes .sl')],dz=q[q.length-1].querySelector('input');dz.value=6;dz.oninput();o.set=L.S.f_eDz===6&&L.S.u_eDz===2;
          const b=L.EY.dz;await w(400);o.fast=L.EY.dz-b;q[q.length-1].querySelector('.rs').click();B('auto').click();o.n=q.length;o.shown=!document.querySelector('#ptPanel #pt_fsEyes').hidden;return o}""")
        check(r['shown'] and r['n']==11 and r['set'],"Eyes section: 11 sliders, set for this float only")
        check('1' in r['tired'] and set(r['tired'].split(','))<={'1','2'},"Tired is held, with slow blinks (%s)"%r['tired'])
        check(0.02<r['slow']<0.3 and r['fast']>r['slow'],"Dizzy turns slowly (%.3f rad in a second), faster on the slider"%r['slow'])
        r=await pg.evaluate("""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),L=PTH.L,o={},c=(id,v)=>document.querySelector('#ptPanel #pt_'+id+' button[data-v="'+v+'"]').click();o.re=[];
          for(const t of ['split','gem','slit','sharp']){c('etSeg',t);await w(250);o.re.push(!document.querySelector('#ptPanel #pt_reRow').hidden)}
          o.own=L.S.f_eT==='sharp'&&L.S.u_eT==='arch';L.S.light=((L.B.head*180/Math.PI)%360+360)%360;await w(2500);o.lit=L.EY.pu;L.S.light=(L.S.light+180)%360;await w(4000);o.dark=L.EY.pu;
          c('reSeg','off');await w(4000);o.off=L.EY.pu;c('reSeg','on');c('etSeg','arch');L.S.light=39;return o}""")
        check(r['re']==[False,False,True,True] and r['own'],"eye types: each float its own; the pupil switch only on Slit and Sharp")
        check(r['dark']>r['lit']+0.5 and abs(r['off']-1)<0.15,"the pupil: %.2f facing the light, %.2f in shade, %.2f switched off"%(r['lit'],r['dark'],r['off']))
        r=await pg.evaluate("async()=>{dispatchEvent(new KeyboardEvent('keydown',{code:'KeyW'}));await new Promise(r=>setTimeout(r,2500));const s=PTH.L.B.speed;dispatchEvent(new KeyboardEvent('keyup',{code:'KeyW'}));return s}")
        check(r>20,"Game mode: W moves him (%.0f)"%r)
        await pg.select_option('#charSel','pooltoy'); await pg.wait_for_timeout(500)
        check(await pg.evaluate("document.querySelector('#view').closest('.ptk:not(body)').classList.contains('ptl')"),"the pool look is on for the Pooltoy")
        check(await pg.evaluate("PTH.L.S.shape")=='toy',"Pooltoy brings back the first pooltoy")
        await pg.select_option('#charSel','sergal2'); await pg.wait_for_timeout(2500)
        check(await pg.evaluate("!document.querySelector('#view').closest('.ptk:not(body)').classList.contains('ptl')"),"and off again for the sergal")
        check(await pg.evaluate("!PTH.on&&prims.length>0"),"back to the sergal")
        check(not errs,"no page errors %s"%errs[:1]); await b.close()
    print("\n%d failures"%len(fails));sys.exit(1 if fails else 0)
asyncio.run(main())
