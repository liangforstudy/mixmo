#!/usr/bin/env python3
"""leaks.py - air, leaks and spillage on the floats, live in Mixmo. usage: leaks.py Mixmo.html outdir  (THREE_DIR as pt_mixmo.py)"""
import asyncio,sys,os
MIXF,OUTD=sys.argv[1],sys.argv[2];sys.argv=['x','-','-','/tmp']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'shots.py')).read().split('async def main')[0])
fails=[]
def check(ok,w): print(('  ok   ' if ok else '  FAIL ')+w); (None if ok else fails.append(w))
async def main():
    async with async_playwright() as pw:
        b,pg,errs=await page(pw,MIXF,"",stop=False)
        await pg.wait_for_function("typeof R3!=='undefined'&&R3.ok",timeout=120000,polling=250)
        await pg.evaluate("()=>{window.run=s=>{for(let i=0;i<s*60;i++)PTH.L.step(4)};window.btn=(id,v)=>document.querySelector('#ptPanel #pt_'+id+(v!==undefined?' button[data-v=\"'+v+'\"]':'')).click()}")
        for k in ('unicorn','flamingo'):
            await pg.select_option('#charSel','pooltoy_'+k); await pg.wait_for_timeout(3000)
            r=await pg.evaluate("()=>{const L=PTH.L;run(5);return{f:L.LK.f,w:L.amounts().water/L.ROOM,fl:L.CO[0].fs,floor:L.S.floor}}")
            check(abs(r['f']-1)<1e-6 and r['fl']==1 and abs(r['w']-0.45)<0.01 and r['floor']=='carpet',k+": starts firm and sealed, on carpet %s"%r)
            # a real tap on his ring
            await pg.evaluate("()=>btn('pokeSeg','pin')")
            xy=await pg.evaluate("()=>{const L=PTH.L,r=R3.rd.domElement.getBoundingClientRect(),o=L.TOY.Bl[3].a,v=new R3.T.Vector3(o[0],o[1]+8,o[2]).project(R3.cam);return[r.left+(v.x+1)/2*r.width,r.top+(1-v.y)/2*r.height]}")
            await pg.mouse.click(xy[0],xy[1]); await pg.wait_for_timeout(200)
            n1=await pg.evaluate("PTH.L.LK.holes.length")
            await pg.mouse.move(xy[0],xy[1]); await pg.mouse.down(); await pg.mouse.move(xy[0]+60,xy[1],steps=4); await pg.mouse.up()
            v=await pg.evaluate("[...'0'].map(()=>{const r=R3.rd.domElement.getBoundingClientRect();return[r.left+12,r.top+r.height*.25]})[0]"); await pg.mouse.click(v[0],v[1])
            check(n1==1 and await pg.evaluate("PTH.L.LK.holes.length")==1,k+": a tap pokes one hole; a drag or a miss pokes none")
            r=await pg.evaluate("""()=>{const L=PTH.L,o={},W=()=>L.amounts().water,clean=()=>{btn('bRefill');run(4)};btn('pokeSeg','off');clean();
              const ring=i=>L.TOY.Bl[i].a,poke=(i,y,s)=>{const p=ring(i),l=Math.hypot(p[0],p[2]),f=[p[0]/l,0,p[2]/l];return L.pokeRay([p[0]*4,y,p[2]*4],[-f[0],0,-f[2]],s)};
              poke(18,8,'nick');let w=W(),a=L.AIR;run(1);o.low=[w-W(),a-L.AIR];clean();
              btn('valveSeg','1');w=W();a=L.AIR;run(1);o.top=[w-W(),a-L.AIR];clean();
              o.T={};for(const s of ['pin','nick','tear']){poke(18,8,s);let t=0;while(!L.LK.limp&&t<200){run(0.25);t+=0.25}o.T[s]=t;o.left=L.LK.f;if(s==='nick'){const hi=()=>Math.max(...L.TOY.Bl.map(q=>q.a[1]));o.low2=hi();run(3);o.end=[L.LK.f,L.LK.flt,hi(),L.CR.a];L.S.flat0=0.5;run(1);o.half=[L.LK.flt,hi()];L.S.flat0=0.91;run(1);L.setSpeed(175);run(2);o.sp=L.B.speed;L.jump(1);o.vm=L.B.vm;L.setSpeed(0)}clean()}
              o.back=[L.LK.f,W()/L.ROOM,L.CO[0].fs];
              for(const sp of ['full','weak']){if(sp==='weak'){L.S.firm=0.6;run(1)}L.S.floor='smooth';L.setSpeed(175);run(2);const x=L.B.x,z=L.B.z;run(4);o[sp]=Math.hypot(L.B.x-x,L.B.z-z)/4;L.setSpeed(0)}L.S.floor='carpet';clean();
              L.S.firm=1.3;run(0.3);o.over=[L.LK.f,L.LK.swell,L.LK.seam];run(20);o.vent=[L.LK.f,L.LK.seam];L.S.firm=1;run(1);
              L.S.floor='smooth';run(1);L.LK.pud.length=0;poke(18,8,'tear');run(1.5);btn('bPatch');run(1);o.pud=L.LK.pud.length;const u=L.LK.pud[0]&&[L.LK.pud[0].x,L.LK.pud[0].z];L.setSpeed(175);run(4);L.setSpeed(0);const u2=L.LK.pud[0]&&[L.LK.pud[0].x,L.LK.pud[0].z];o.stay=!!u&&!!u2&&Math.hypot(u[0]-u2[0],u[1]-u2[1])<1;run(50);o.p50=L.LK.pud.length;run(15);o.p65=L.LK.pud.length;L.S.floor='carpet';
              clean();const t0=W()+L.AIR;L.S.firm=0.3;run(2);L.S.fill=0.8;run(1);o.pour=[L.LK.f,W()/L.ROOM];L.S.fill=0.45;run(1);clean();
              L.LK.holes.length=0;poke(18,8,'nick');const p0=[L.B.x,L.B.z];run(3);o.n0=Math.hypot(L.B.x-p0[0],L.B.z-p0[1]);clean();L.S.nudge='on';poke(18,8,'nick');const p1=[L.B.x,L.B.z];run(3);o.n1=Math.hypot(L.B.x-p1[0],L.B.z-p1[1]);L.S.nudge='off';clean();return o}""")
            check(r['low'][0]>1000 and r['low'][1]<1,k+": a low hole leaks water only %s"%r['low'])
            check(r['top'][1]>1000 and r['top'][0]<1,k+": the open valve on top leaks air only %s"%r['top'])
            T=r['T'];check(45<T['pin']<80 and 14<T['nick']<28 and 3<T['tear']<8,k+": emptied in %s s"%T)
            check(r['sp']<1 and r['vm']=='ground',k+": empty he can't move or jump")
            # PF-3d (2026-12-08): empty, he stays himself, stretched flat (no pile sheet); "Flattest when empty" at 0.5 stops half way
            e,w=r['end'],r['half'];check(e[0]<0.04 and abs(e[1]-0.91)<0.02 and e[2]<35 and e[3]==0,k+": empty he stays himself, flat at the default 0.91 (%.2f, highest %.1f), no pile sheet (%.2f)"%(e[1],e[2],e[3]))
            check(abs(w[0]-0.5)<0.02 and w[1]>e[2],k+": Flattest when empty 0.5 stops half way (%.2f, highest %.1f)"%(w[0],w[1]))
            check(abs(r['back'][0]-1)<0.01 and abs(r['back'][1]-0.45)<0.01,k+": refill brings him back %s"%r['back'])
            check(r['full']>r['weak']*1.2>0,k+": weak, he is slower (%.0f then %.0f cm/s)"%(r['full'],r['weak']))
            check(r['over'][0]>1.1 and r['over'][1]>1.03 and r['over'][2] and r['vent'][0]<1.03 and not r['vent'][1],k+": overfilled he swells, then a seam hisses it off %s %s"%(r['over'],r['vent']))
            check(r['pud']>0 and r['stay'] and r['p50']>0 and r['p65']==0,k+": the puddle stays put and dries in about a minute on smooth (%s)"%[r['pud'],r['stay'],r['p50'],r['p65']])
            check(abs(r['pour'][1]-0.8)<0.02 and r['pour'][0]<1.02,k+": pouring water into a slack toy fills him %s"%r['pour'])
            check(r['n0']<1 and r['n1']>5,k+": leaks push him only when switched on (%.1f, %.1f cm)"%(r['n0'],r['n1']))
        r=await pg.evaluate("""()=>{const L=PTH.L,o={},C=L.CR,ext=()=>{let h=0,w=0;for(let i=0;i<C.n;i++){h=Math.max(h,C.P[i*3+1]);w=Math.max(w,Math.hypot(C.P[i*3],C.P[i*3+2]))}return[h,w]};
          btn('emptySeg','pile');btn('bRefill');run(3);L.S.fill=0;run(1);L.S.firm=0;run(6);o.pile=[C.a,...ext()];let h=L.B.head;L.B.spin=true;run(2);o.turn=Math.abs(L.B.head-h);
          const p0=C.P.slice();btn('laySeg','flat');run(2);o.flat=ext();btn('laySeg','crumpled');run(4);o.back=ext();let d=0;for(let i=0;i<p0.length;i++)d=Math.max(d,Math.abs(p0[i]-C.P[i]));o.same=d;
          btn('godSeg','on');h=L.B.head;run(2);o.gturn=Math.abs(L.B.head-h);o.flare=ext();L.B.spin=false;run(3);const q=C.P.slice();run(0.5);let m=0;for(let i=0;i<q.length;i++)m=Math.max(m,Math.abs(q[i]-C.P[i]));o.wrig=m;
          const x=L.B.x,z=L.B.z;L.setSpeed(62);run(4);o.inch=Math.hypot(L.B.x-x,L.B.z-z);L.setSpeed(0);btn('godSeg','off');run(3);const x2=L.B.x,z2=L.B.z;L.setSpeed(62);run(2);o.dead=Math.hypot(L.B.x-x2,L.B.z-z2);L.setSpeed(0);L.drop();run(4);o.nan=!isFinite(ext()[0]+ext()[1]);btn('bRefill');run(3);o.gone=[C.a,L.LK.f];L.S.fill=0.45;run(1);return o}""")
        q=await pg.evaluate("""()=>{const L=PTH.L,C=L.CR,o={},start=()=>{btn('bRefill');run(4);L.S.fill=0;run(1);L.LK.fseen=NaN;L.S.firm=1;run(0.5)};L.S.seedR='off';
          const fp=()=>[...C.P].map(v=>Math.round(v)),pile=n=>{start();L.S.seed=n;L.S.firm=0;run(14);return fp()},df=(a,b)=>{let d=0;for(let i=0;i<a.length;i++)d+=Math.abs(a[i]-b[i]);return d/a.length};
          const a=pile(7),b=pile(8),c=pile(7);o.same=df(a,c);o.diff=df(a,b);
          start();L.S.firm=0.45;run(2);o.before=L.LK.crk;L.S.firm=0.2;run(3);o.mid=[L.LK.crk,C.a];L.S.crAt=0.15;run(4);o.late=L.LK.crk;L.S.crAt=0.4;
          start();L.S.firm=0.12;run(3);L.S.firm=0;let mx=0,pr=C.k,n=0;while((C.a<1||C.k<0.97)&&n<900){L.step(4);n++}o.settle=n/60;
          L.S.seedR='on';const ss=new Set();for(let i=0;i<6;i++){start();L.S.firm=0.1;run(1);ss.add(L.S.seed)}o.seeds=ss.size;start();L.S.fill=0.45;run(1);return o}""")
        check(q['before']==0 and 0.2<q['mid'][0]<0.55 and q['mid'][1]==0 and q['late']<0.02,"he bunches up before he is empty, from the slider's firmness down %s"%q)
        check(q['settle']>2,"the pile takes %.1f s to settle"%q['settle'])
        check(q['same']<1.5 and q['diff']>2.5,"a variant is the same pile every time (%.1f), another is different (%.1f)"%(q['same'],q['diff']))
        check(q['seeds']>=4,"a new pile each time (%d of 6)"%q['seeds'])
        check(r['pile'][0]==1 and 9<r['pile'][1]<32 and 30<r['pile'][2]<75,"empty: a crumpled pile (%.0f cm high, %.0f cm out)"%tuple(r['pile'][1:]))
        check(r['flat'][0]<3 and r['flat'][1]>90 and r['same']<6 and abs(r['back'][0]-r['pile'][1])<4,"laid flat and crumpled again: the same pile (moved %.1f cm)"%r['same'])
        check(r['turn']<0.2 and r['dead']<1,"empty: he can't turn or move")
        check(r['gturn']>3 and r['flare'][1]>r['pile'][2]*1.3 and r['wrig']>1.5 and r['inch']>15,"god mode: the pile spins and flares (%.0f cm), wriggles and inches along (%.0f cm)"%(r['flare'][1],r['inch']))
        check(not r['nan'] and r['gone'][0]==0 and abs(r['gone'][1]-1)<0.01,"dropped, then refilled: whole again %s"%r['gone'])
        # live
        await pg.evaluate("()=>{const L=PTH.L;btn('bRefill');run(3);const p=L.TOY.Bl[4].a,l=Math.hypot(p[0],p[2]);L.pokeRay([p[0]*4,20,p[2]*4],[-p[0]/l,0,-p[2]/l],'nick')}")
        await pg.wait_for_timeout(5000);await pg.locator('#view').screenshot(path=os.path.join(OUTD,'leak_live.png'))
        r=await pg.evaluate("()=>({n:document.querySelector('#ptPanel #pt_leakNote').textContent,f:PTH.L.S.firm,fill:PTH.L.S.fill,want:PTH.L.S.want})")
        check('1 hole' in r['n'] and 'leaking' in r['n'] and r['f']<1 and abs(r['want']-0.45)<0.01,"live: the note and sliders follow the leak %s"%r)
        await pg.evaluate("()=>{btn('sndSeg','on')}");await pg.wait_for_timeout(300);await pg.evaluate("()=>btn('sndSeg','off')")
        await pg.evaluate("()=>{PTH.L.S.firm=0.4}");await pg.wait_for_timeout(2500)
        check(await pg.evaluate("[5,6,4].includes(PTH.L.EY.now)"),"weak: his eyes strain, wide or dizzy, not sleepy")
        await pg.select_option('#charSel','pooltoy');await pg.wait_for_timeout(800)
        check(await pg.evaluate("PTH.L.LK.f===1&&PTH.L.LK.holes.length===0&&document.querySelector('#ptPanel #pt_fsLeak').hidden"),"the first pooltoy stays sealed")
        check(not errs,"no page errors %s"%errs[:1]); await b.close()
    print("\n%d failures"%len(fails));sys.exit(1 if fails else 0)
asyncio.run(main())
