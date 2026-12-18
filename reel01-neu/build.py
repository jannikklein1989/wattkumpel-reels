import random,math
L0,RID,R1,T,B=530,770,1020,640,1170
obst=(672,612,744,718)
def ov(a,b): return not(a[2]<b[0] or a[0]>b[2] or a[3]<b[1] or a[1]>b[3])
pw,ph,g=50,74,4
def grid(x0,x1,side):
    s="";n=0
    cols=int((x1-x0+g)//(pw+g)); rows=int((B-T-20+g)//(ph+g))
    ox=x0+((x1-x0)-(cols*(pw+g)-g))/2; oy=T+12
    for r in range(rows):
        for c in range(cols):
            x=ox+c*(pw+g); y=oy+r*(ph+g)
            if ov((x-4,y-4,x+pw+4,y+ph+4),obst): continue
            n+=1
            s+=(f'<g class="pv pv{side}"><rect x="{x+3:.0f}" y="{y+4:.0f}" width="{pw}" height="{ph}" fill="#000" opacity=".35"/>'
                f'<rect x="{x:.0f}" y="{y:.0f}" width="{pw}" height="{ph}" fill="url(#pvg)" stroke="#d5dbe2" stroke-width="2"/>'
                f'<rect x="{x:.0f}" y="{y:.0f}" width="{pw}" height="{ph}" fill="url(#cells)"/>'
                f'<path d="M{x+2:.0f},{y+ph*.6:.0f} L{x+pw-2:.0f},{y+ph*.25:.0f}" stroke="#fff" stroke-opacity=".22" stroke-width="9"/></g>')
    return s,n
pvL,nL=grid(L0+6,RID-6,'L'); pvR,nR=grid(RID+6,R1-6,'R')
print('panels',nL,nR)
K=1.12
w=lambda t: round(t/K,3)
TT=dict(falsch=w(1.6),klar=w(2.72),zwanzig=w(4.48),aber=w(7.04),morgens=w(8.32),abends=w(9.2),genau=w(9.84),und=w(11.84),dreissig=w(14.88),plus=w(16.24),doppelt=w(18.0),also=w(19.92),beide=w(20.48),schauen=w(22.12),ertrag=w(23.92),morgen=w(27.12),nrw=w(28.08),staunen=w(29.2),schick=w(31.8),vend=w(33.68))
ST=TT['vend']+0.35   # stamp start
DUR=round(ST+2.0+0.35,2)
print(TT,ST,DUR)
grain="".join(f'<circle cx="{random.uniform(0,1080):.0f}" cy="{random.uniform(0,1920):.0f}" r="{random.uniform(.5,1.4):.1f}" fill="#062118" opacity=".07"/>' for _ in range(1400))
html=f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="fonts/local.css">
<style>
*{{box-sizing:border-box}}
html,body{{margin:0;width:1080px;height:1920px;background:#062118;overflow:hidden}}
#stage{{position:absolute;inset:0}}
#card{{position:absolute;inset:34px;background:#fff;border-radius:56px;overflow:hidden}}
#bg{{position:absolute;inset:0}}
.blob{{position:absolute;border-radius:50%;filter:blur(80px);opacity:.28}}
#grid{{position:absolute;inset:0;background-image:linear-gradient(#06211810 1px,transparent 1px),linear-gradient(90deg,#06211810 1px,transparent 1px);background-size:72px 72px}}
#streak{{position:absolute;top:-200px;left:0;width:160px;height:2400px;background:linear-gradient(90deg,transparent,#3DDC9722,transparent);transform:rotate(18deg)}}
#ghost{{position:absolute;right:-40px;bottom:120px;font:800 520px/1 Unbounded;color:#06211808;white-space:nowrap}}
.k{{position:absolute;left:56px;top:166px;font:600 26px Unbounded;letter-spacing:.22em;color:#17955A}}
.badge{{position:absolute;right:56px;top:154px;font:700 24px Unbounded;color:#fff;background:#062118;padding:12px 22px;border-radius:40px}}
.prog{{position:absolute;right:56px;top:212px;width:150px;height:6px;border-radius:3px;background:#06211822}} .prog i{{display:block;width:10.7%;height:100%;background:#17955A;border-radius:3px}}
.hl{{position:absolute;left:52px;top:222px;font:800 124px/1.02 Unbounded;color:#062118;letter-spacing:-.02em;white-space:nowrap}}
.sl{{position:absolute;left:58px;top:352px;font:italic 400 88px/1.05 Fraunces;color:#062118;white-space:nowrap}} .sl em,.hl em{{color:#17955A;font-style:inherit}}
.m{{display:block;overflow:hidden;padding-bottom:6px}} .m>span{{display:inline-block}}
.src{{position:absolute;left:58px;font:500 18px Unbounded;letter-spacing:.1em;color:#7a8a80}}
.ki{{position:absolute;font:600 15px Unbounded;letter-spacing:.12em;color:#fff;background:#06211899;padding:6px 12px;border-radius:20px}}
.big{{position:absolute;left:0;right:0;text-align:center;font:800 290px/1 Unbounded;color:#062118;letter-spacing:-.04em}}
.big small{{font-size:150px}}
.cap{{position:absolute;left:0;right:0;text-align:center;font:italic 400 76px/1.1 Fraunces;color:#062118}} .cap em{{color:#17955A;font-style:italic}}
.kick{{position:absolute;left:0;right:0;text-align:center;font:700 34px Unbounded;letter-spacing:.18em;color:#17955A}}
.bar{{position:absolute;left:120px;height:84px;border-radius:20px}}
.barl{{position:absolute;left:120px;font:700 28px Unbounded;letter-spacing:.08em}}
.pill{{position:absolute;left:70px;right:70px;height:150px;border-radius:75px;background:#062118;color:#fff;display:flex;align-items:center;padding-left:150px;font:700 44px/1.1 Unbounded}}
.pill b{{position:absolute;left:22px;top:22px;width:106px;height:106px;border-radius:50%;background:#3DDC97;color:#062118;display:flex;align-items:center;justify-content:center;font:800 54px Unbounded}}
.out{{position:absolute;left:70px;right:70px;border-radius:70px;background:#062118;color:#fff;text-align:center;font:700 60px/1.25 Unbounded;padding:56px 40px}}
.out em{{color:#3DDC97;font-style:normal;white-space:nowrap}}
#veil{{position:absolute;inset:0;background:#062118}}
#h3a,#h3,#s3,#h4,#s4,#h6,#s6,#h7,#n2,#n5,#steps,#aus,#out,#photo,#tag7,#veil,#stamp,#ring{{display:none}}
#stamp{{position:absolute;left:60px;right:60px;top:820px;height:220px;border-radius:110px;background:#3DDC97;color:#062118;display:flex;align-items:center;justify-content:center;font:800 50px Unbounded;letter-spacing:.02em;white-space:nowrap}}
#ring{{position:absolute;left:540px;top:930px;width:20px;height:20px;margin:-10px;border-radius:50%;border:2px solid #3DDC97}}
.photo{{position:absolute;left:70px;right:70px;top:560px;height:1000px;border-radius:40px;overflow:hidden;background:#000}}
.photo img{{width:100%;height:100%;object-fit:cover}}
.lab{{font:700 28px Unbounded;letter-spacing:.12em;fill:#062118}} .lab2{{font:italic 400 38px Fraunces;fill:#17955A}}
</style></head><body><div id="stage"><div id="card">
<div id="bg"><div class="blob" id="b1" style="width:700px;height:700px;left:-200px;top:300px;background:#3DDC97"></div><div class="blob" id="b2" style="width:600px;height:600px;right:-200px;top:1100px;background:#17955A"></div><div id="grid"></div><div id="streak"></div><div id="ghost">1/14</div>
<svg width="1012" height="1852" style="position:absolute;left:0;top:0"><g id="grain">{grain}</g></svg></div>

<!-- PLAN WINDOW -->
<svg id="plan" width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:-34px;top:-34px">
<defs>
<linearGradient id="pvg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2e4f80"/><stop offset=".55" stop-color="#172b4d"/><stop offset="1" stop-color="#0d1830"/></linearGradient>
<pattern id="cells" width="8.33" height="7.4" patternUnits="userSpaceOnUse"><path d="M8.33 0V7.4M0 7.4H8.33" stroke="#86a4cc" stroke-opacity=".5" stroke-width=".8" fill="none"/></pattern>
<radialGradient id="sunlight"><stop offset="0" stop-color="#fff3c4" stop-opacity=".6"/><stop offset="1" stop-color="#fff3c4" stop-opacity="0"/></radialGradient>
<clipPath id="win"><rect x="70" y="590" width="940" height="1185" rx="40"/></clipPath>
<clipPath id="wipe"><circle id="wc" cx="540" cy="1180" r="1100"/></clipPath>
<clipPath id="westclip"><rect id="wcl" x="{L0-20}" y="{T-60}" width="{RID-L0+20}" height="{B-T+120}"/></clipPath>
</defs>
<g clip-path="url(#win)"><g clip-path="url(#wipe)">
<rect x="70" y="590" width="940" height="1185" fill="#f3f3f1"/>
<g id="world">
<image href="plate.png" x="0" y="0" width="1536" height="2720"/>
<polygon id="litR" points="{RID},{T-40} {R1},{T} {R1},{B} {RID},{B}" fill="#fff6cc" opacity="0" style="mix-blend-mode:screen"/>
<polygon id="litL" points="{L0},{T} {RID},{T-40} {RID},{B} {L0},{B}" fill="#fff6cc" opacity="0" style="mix-blend-mode:screen"/>
<g id="pvRg">{pvR}</g><g clip-path="url(#westclip)"><g id="pvLg">{pvL}</g></g>
<line id="wline" x1="{RID}" y1="{T-50}" x2="{RID}" y2="{B+50}" stroke="#3DDC97" stroke-width="8" opacity="0"/>
<g id="labL"><path id="llL" d="M{L0+70},{T+120} L{L0+70},{T-60}" fill="none" stroke="#062118" stroke-width="4" stroke-dasharray="300" stroke-dashoffset="300"/><circle id="dL" cx="{L0+70}" cy="{T+120}" r="10" fill="#062118"/>
<g id="ltL"><rect x="{L0-140}" y="{T-180}" width="330" height="120" rx="24" fill="#fff" stroke="#062118" stroke-width="4"/><text x="{L0-114}" y="{T-134}" class="lab">WESTDACH</text><text x="{L0-114}" y="{T-84}" class="lab2">abends Strom</text></g></g>
<g id="labR"><path id="llR" d="M{R1-80},{T+120} L{R1-80},{T-60}" fill="none" stroke="#062118" stroke-width="4" stroke-dasharray="300" stroke-dashoffset="300"/><circle id="dR" cx="{R1-80}" cy="{T+120}" r="10" fill="#062118"/>
<g id="ltR"><rect x="{R1-250}" y="{T-180}" width="330" height="120" rx="24" fill="#fff" stroke="#062118" stroke-width="4"/><text x="{R1-224}" y="{T-134}" class="lab">OSTDACH</text><text x="{R1-224}" y="{T-84}" class="lab2">morgens Strom</text></g></g>
</g>
<circle id="sl" cx="960" cy="800" r="560" fill="url(#sunlight)" opacity="0" style="mix-blend-mode:soft-light"/>
<g id="sun" transform="translate(960,690)" opacity="0"><circle r="30" fill="#f4c542"/><g stroke="#f4c542" stroke-width="4" stroke-linecap="round">{"".join(f'<line x1="0" y1="-42" x2="0" y2="-56" transform="rotate({a})"/>' for a in range(0,360,30))}</g></g>
<g id="compass" transform="translate(940,1700)"><circle r="30" fill="#fff" stroke="#062118" stroke-width="3"/><path d="M0,-22 L9,8 L0,2 L-9,8Z" fill="#062118"/><text y="-38" text-anchor="middle" style="font:700 20px Unbounded;fill:#062118">N</text></g>
</g></g>
<g id="cnt" transform="translate(540,1520)"><g id="cntI"><rect x="-230" y="-52" width="460" height="96" rx="48" fill="#062118"/><text id="cntT" y="14" text-anchor="middle" style="font:800 44px Unbounded;fill:#fff">0 MODULE</text></g></g>
</svg>
<div class="ki" id="kiPlan" style="left:56px;top:1700px">KI-ILLUSTRATION</div>

<!-- PHOTO -->
<div class="photo" id="photo"><img id="clipimg" src="clip/0001.jpg"><div class="ki" style="left:20px;bottom:20px">KI-CLIP</div></div>
<div id="tag7" class="out" style="top:1400px;font-size:40px;padding:30px">☕ 7 Uhr: Strom vom <em>Ostdach</em></div>

<!-- HEADERS -->
<div class="k" id="kick">MYTHOS ODER WAHRHEIT?</div><div class="badge">1/14</div><div class="prog"><i></i></div>
<div class="hl" id="h1"><span class="m"><span>NUR SÜDEN?</span></span></div>
<div class="sl" id="s1"><span class="m"><span>falsch <em>gedacht.</em></span></span></div>
<div class="hl" id="h3a"><span class="m"><span>ABER.</span></span></div>
<div class="hl" id="h3"><span class="m"><span>MORGENS</span></span></div>
<div class="sl" id="s3"><span class="m"><span>und <em>abends</em> Strom.</span></span></div>
<div class="hl" id="h4"><span class="m"><span>GENAU DANN,</span></span></div>
<div class="sl" id="s4"><span class="m"><span>wenn du ihn <em>brauchst.</em></span></span></div>
<div class="hl" id="h6"><span class="m"><span>PLUS: DOPPELT</span></span></div>
<div class="sl" id="s6"><span class="m"><span>so viele <em>Module.</em></span></span></div>
<div class="hl" id="h7"><span class="m"><span>ALSO:</span></span></div>
<div class="src" id="srcPlan" style="top:478px">ERTRÄGE: PVGIS 5.3 (EU-KOMMISSION)</div>

<!-- NUMBER 2 -->
<div id="n2"><div class="kick" style="top:420px">OST-WEST BRINGT</div><div class="big" style="top:520px"><span id="n2v">−0</span><small> %</small></div>
<div class="cap" style="top:880px">weniger <em>pro kWp</em> als Süd.</div>
<div class="barl" style="top:1080px">SÜD · 1.074 kWh/kWp</div><div class="bar" id="barS" style="top:1130px;width:840px;background:#062118"></div>
<div class="barl" style="top:1260px;color:#17955A">OST-WEST · 873 kWh/kWp</div><div class="bar" id="barO" style="top:1310px;width:683px;background:#3DDC97"></div>
<div class="src" style="top:1450px">PVGIS 5.3 · BEISPIEL FRANKFURT · 30° NEIGUNG · HAMBURG/MÜNCHEN ÄHNLICH (−19 / −20 %)</div></div>

<!-- NUMBER 5 -->
<div id="n5"><div class="kick" style="top:420px">JEDE SELBST GENUTZTE kWh</div><div class="big" style="top:520px"><small>&gt;</small><span id="n5v">0</span><small> ct</small></div>
<div class="cap" style="top:880px">bleiben in <em>deiner</em> Tasche.</div>
<div class="cap" style="top:1080px;font-size:54px">statt Netzstrom für Ø <em>37,3 ct</em></div>
<div class="src" style="top:1450px">BDEW-STROMPREISANALYSE 10/2026 · HAUSHALT 3.500 kWh</div></div>

<!-- STEPS -->
<div id="steps">
<div class="pill" id="p1" style="top:520px"><b>1</b>Beide Dachseiten checken.</div>
<div class="pill" id="p2" style="top:720px"><b>2</b>Schauen, wann du Strom brauchst.</div>
<div class="pill" id="p3" style="top:920px;font-size:40px"><b>3</b>Ertrag für deine Region rechnen lassen.</div>
<div class="cap" style="top:1180px;font-size:58px" id="stepcap">so rechnest du <em>ehrlich.</em></div>
</div>

<!-- AUSBLICK -->
<div id="aus"><div class="kick" style="top:470px" id="ausk">MORGEN · DEIN BUNDESLAND, EHRLICH GERECHNET · 2/16</div>
<div class="big" style="top:620px;font-size:250px" id="nrw">NRW.</div>
<div class="cap" style="top:960px" id="ausc">da staunen sogar <em>Monteure.</em></div></div>

<!-- OUTRO -->
<div class="out" id="out" style="top:640px">Schick das jemandem mit <em>Ost-West-Dach.</em> ↗</div>

<!-- STAMP -->
<div id="veil"></div><div id="ring"></div><div id="stamp">EHRLICH GERECHNET.</div>
</div></div>
<script src="gsap.min.js"></script>
<script>
document.querySelectorAll('.hl,.sl').forEach(e=>{{let f=parseFloat(getComputedStyle(e).fontSize);const d=e.style.display;e.style.display='block';while(e.scrollWidth>950&&f>40){{f-=2;e.style.fontSize=f+'px';}}e.style.display=d;}});
const T={TT}; const ST={ST}, DUR={DUR};
const cam={{s:.55,cx:768,cy:1330,sx:540,sy:1182}};
const applyCam=()=>document.getElementById('world').setAttribute('transform',`translate(${{cam.sx}},${{cam.sy}}) scale(${{cam.s}}) translate(${{-cam.cx}},${{-cam.cy}})`);
const n={{m:0,a:0,c:0,f:1}};
const tl=gsap.timeline({{paused:true,onUpdate:applyCam}});
const show=(sel,t)=>tl.set(sel,{{display:'block'}},t), hide=(sel,t)=>tl.set(sel,{{display:'none'}},t);
// entrance helpers
const inRise=(sel,t)=>tl.from(sel+' .m>span',{{yPercent:110,duration:.45,ease:'power3.out'}},t);
const inDrop=(sel,t)=>tl.from(sel+' .m>span',{{yPercent:-120,duration:.5,ease:'bounce.out'}},t);
const inSlam=(sel,t)=>tl.from(sel,{{scale:1.7,duration:.32,ease:'power4.in',transformOrigin:'0% 50%'}},t).to(sel,{{scaleY:.9,scaleX:1.04,duration:.06,yoyo:true,repeat:1,transformOrigin:'0% 100%'}},t+.32);
const inSqueeze=(sel,t)=>tl.from(sel,{{scaleX:0,duration:.4,ease:'back.out(1.6)',transformOrigin:'0% 50%'}},t);
const serIn=(sel,t)=>tl.fromTo(sel,{{clipPath:'inset(0 100% 0 0)'}},{{clipPath:'inset(0 0% 0 0)',duration:.55,ease:'power2.out'}},t);
const outUp=(sel,t)=>tl.to(sel+' .m>span',{{yPercent:-110,duration:.25,ease:'power2.in'}},t);
const outFall=(sel,t)=>tl.to(sel,{{y:260,rotation:6,duration:.3,ease:'power2.in'}},t);
// initial display state (frame 0 = S1)
const ALL='#h3a,#h3,#s3,#h4,#s4,#h6,#s6,#h7,#n2,#n5,#steps,#aus,#out,#photo,#tag7,#veil,#stamp,#ring';
tl.set(ALL,{{display:'none'}},0).set('#s1',{{clipPath:'inset(0 100% 0 0)'}},0);
// background motion (continuous)
tl.to('#b1',{{x:260,y:-180,duration:DUR,ease:'sine.inOut'}},0).to('#b2',{{x:-240,y:160,duration:DUR,ease:'sine.inOut'}},0)
  .fromTo('#streak',{{x:-400}},{{x:1500,duration:4,repeat:Math.floor(DUR/4),ease:'none'}},0)
  .to('#grid',{{backgroundPosition:'0px 144px',duration:DUR,ease:'none'}},0);
// S1 hook
serIn('#s1',T.falsch);
// S2 number
hide('#plan,#kiPlan,#h1,#s1,#srcPlan',T.klar); show('#n2',T.klar); tl.set('#ghost',{{textContent:'20%'}},T.klar);
tl.from('#n2 .kick',{{yPercent:120,duration:.4}},T.klar).from('#n2 .big',{{scale:2.2,duration:.35,ease:'power4.in'}},T.klar+.05)
  .to(n,{{a:20,duration:.7,ease:'power2.out'}},T.zwanzig-.1)
  .from('#barS',{{width:0,duration:.7,ease:'power3.out'}},T.zwanzig+.4).from('#barO',{{width:0,duration:.7,ease:'power3.out'}},T.zwanzig+.6);
serIn('#n2 .cap',T.zwanzig+.2);
// S3 solution graphic on plan
hide('#n2',T.aber); show('#plan,#kiPlan,#h3a,#srcPlan',T.aber); tl.set('#ghost',{{textContent:'6–20h'}},T.aber);
tl.fromTo('#wc',{{attr:{{r:0}}}},{{attr:{{r:1100}},duration:.6,ease:'power3.inOut',immediateRender:false}},T.aber)
  .set(cam,{{s:.8,cx:775,cy:960}},T.aber).to(cam,{{s:1.0,cy:905,duration:2.4,ease:'sine.inOut'}},T.aber);
inSlam('#h3a',T.aber); outUp('#h3a',T.morgens-.3); show('#h3,#s3',T.morgens-.05); inDrop('#h3',T.morgens-.05); serIn('#s3',T.abends);
tl.set('#s3',{{clipPath:'inset(0 100% 0 0)'}},T.aber)
  .to('#sun,#sl',{{opacity:1,duration:.01}},T.aber+.2)
  .fromTo('#sun',{{attr:{{transform:'translate(960,690)'}}}},{{attr:{{transform:'translate(120,690)'}},duration:T.genau-T.aber-.2,ease:'sine.inOut'}},T.aber+.2)
  .fromTo('#sl',{{attr:{{cx:960}}}},{{attr:{{cx:120}},duration:T.genau-T.aber-.2,ease:'sine.inOut'}},T.aber+.2)
  .to('#litR',{{opacity:.25,duration:.4}},T.aber+.2).to('#litR',{{opacity:0,duration:.5}},T.abends-.3).to('#litL',{{opacity:.18,duration:.4}},T.abends-.2)
  .from('.pvR',{{scale:1.9,opacity:0,y:-40,transformOrigin:'50% 50%',duration:.3,stagger:.035,ease:'back.out(2.2)'}},T.aber+.5)
  .from('.pvL',{{scale:1.9,opacity:0,y:-40,transformOrigin:'50% 50%',duration:.3,stagger:.035,ease:'back.out(2.2)'}},T.abends-.1)
  .from('#cntI',{{scale:0,transformOrigin:'50% 50%',duration:.35,ease:'back.out(2)'}},T.aber+.4)
  .to(n,{{m:{nR},duration:{nR}*.035+.3,ease:'none'}},T.aber+.5).to(n,{{m:{nR+nL},duration:{nL}*.035+.3,ease:'none'}},T.abends-.1)
  .from('#dR',{{scale:0,transformOrigin:'50% 50%',duration:.2}},T.morgens-.2).to('#llR',{{strokeDashoffset:0,duration:.35}},T.morgens-.15).from('#ltR',{{scale:0,transformOrigin:'50% 100%',duration:.4,ease:'back.out(2)'}},T.morgens+.1)
  .from('#dL',{{scale:0,transformOrigin:'50% 50%',duration:.2}},T.abends).to('#llL',{{strokeDashoffset:0,duration:.35}},T.abends+.05).from('#ltL',{{scale:0,transformOrigin:'50% 100%',duration:.4,ease:'back.out(2)'}},T.abends+.3);
// S4 photo clip
hide('#plan,#kiPlan,#h3,#s3,#srcPlan',T.genau); show('#photo,#h4,#s4,#tag7',T.genau); tl.set('#ghost',{{textContent:'☕'}},T.genau);
tl.fromTo('#photo',{{clipPath:'circle(0% at 50% 50%)'}},{{clipPath:'circle(75% at 50% 50%)',duration:.55,ease:'power3.inOut',immediateRender:false}},T.genau).set('#s4',{{clipPath:'inset(0 100% 0 0)'}},0);
inRise('#h4',T.genau); serIn('#s4',T.genau+.75); inSqueeze('#tag7',T.genau+.9);
tl.to(n,{{f:150,duration:T.und-T.genau,ease:'none'}},T.genau);
// S5 number
hide('#photo,#h4,#s4,#tag7',T.und); show('#n5',T.und); tl.set('#ghost',{{textContent:'ct'}},T.und);
tl.from('#n5 .kick',{{yPercent:120,duration:.4}},T.und).from('#n5 .big',{{yPercent:-60,duration:.5,ease:'bounce.out'}},T.und+.05)
  .to(n,{{c:30,duration:1.4,ease:'power2.out'}},T.dreissig-1.2);
serIn('#n5 .cap',T.und+.8); tl.from('#n5 .cap:nth-of-type(4)',{{scaleX:0,transformOrigin:'50% 50%',duration:.4,ease:'back.out(2)'}},T.dreissig+.3);
// S6 vorher/nachher wipe
hide('#n5',T.plus); show('#plan,#kiPlan,#h6,#s6,#srcPlan',T.plus); tl.set('#ghost',{{textContent:'×2'}},T.plus);
tl.set('#s6',{{clipPath:'inset(0 100% 0 0)'}},0).set(cam,{{s:1.12,cx:775,cy:905}},T.plus).set('#litL,#litR,#sun,#sl',{{opacity:0}},T.plus)
  .set('#wcl',{{attr:{{x:{RID},width:0}}}},T.plus).set(n,{{m:{nR}}},T.plus).set('#labL,#labR',{{display:'none'}},T.plus)
  .fromTo('#wc',{{attr:{{r:0}}}},{{attr:{{r:1100}},duration:.5,ease:'power3.inOut',immediateRender:false}},T.plus)
  .set('#wline',{{opacity:1}},T.doppelt-.3)
  .to('#wcl',{{attr:{{x:{L0-20},width:{RID-L0+20}}},duration:.9,ease:'power2.inOut'}},T.doppelt-.3)
  .to('#wline',{{attr:{{x1:{L0-20},x2:{L0-20}}},duration:.9,ease:'power2.inOut'}},T.doppelt-.3).set('#wline',{{opacity:0}},T.doppelt+.65)
  .to(n,{{m:{nR+nL},duration:.9,ease:'none'}},T.doppelt-.3)
  .to('#cntI',{{scale:1.18,transformOrigin:'50% 50%',duration:.15,yoyo:true,repeat:1}},T.doppelt+.6);
inSqueeze('#h6',T.plus+.05); serIn('#s6',T.doppelt+.5);
// S7 steps
hide('#plan,#kiPlan,#h6,#s6,#srcPlan',T.also); show('#steps,#h7',T.also); tl.set('#ghost',{{textContent:'3'}},T.also);
inDrop('#h7',T.also);
tl.set('#h7',{{top:300}},T.also).from('#p1',{{xPercent:-110,duration:.45,ease:'power3.out'}},T.beide-.1)
  .from('#p2',{{scaleX:0,transformOrigin:'0% 50%',duration:.45,ease:'back.out(1.5)'}},T.schauen-.1)
  .from('#p3',{{yPercent:-200,duration:.55,ease:'bounce.out'}},T.ertrag-.1).set('#stepcap',{{clipPath:'inset(0 100% 0 0)'}},0);
serIn('#stepcap',T.ertrag+1.0);
// S8 Ausblick
hide('#steps,#h7',T.morgen); show('#aus',T.morgen); tl.set('#ghost',{{textContent:'2/16'}},T.morgen).set('#ausc',{{clipPath:'inset(0 100% 0 0)'}},0);
tl.from('#ausk',{{scaleX:0,transformOrigin:'50% 50%',duration:.4,ease:'back.out(1.6)'}},T.morgen)
  .from('#nrw',{{scale:2.4,duration:.3,ease:'power4.in'}},T.nrw-.15).to('#nrw',{{scaleY:.88,duration:.06,yoyo:true,repeat:1,transformOrigin:'50% 100%'}},T.nrw+.15);
serIn('#ausc',T.staunen);
// S9 Schluss-Satz
outFall('#aus',T.schick-.35); hide('#aus',T.schick-.04); show('#out',T.schick-.1); tl.from('#out',{{yPercent:-160,rotation:-4,duration:.55,ease:'bounce.out'}},T.schick-.1);
// S10 Stempel
show('#veil,#ring',ST); tl.set('#stamp',{{display:'flex'}},ST);
tl.fromTo('#veil',{{clipPath:'inset(100% 0 0 0)'}},{{clipPath:'inset(0% 0 0 0)',duration:.25,ease:'power3.out'}},ST)
  .fromTo('#stamp',{{scale:2.6,rotation:-12,opacity:0}},{{scale:1,rotation:-4,opacity:1,duration:.28,ease:'power4.in'}},ST+.15)
  .to('#stamp',{{scaleY:.86,scaleX:1.06,duration:.07,yoyo:true,repeat:1}},ST+.43)
  .fromTo('#ring',{{scale:1,opacity:1}},{{scale:60,opacity:0,duration:.7,ease:'power2.out'}},ST+.43)
  .to('#card',{{keyframes:[{{x:12}},{{x:-12}},{{x:10,y:6}},{{x:-10,y:-6}},{{x:6}},{{x:0,y:0}}],duration:.36}},ST+.43);
// loop back to frame 0 state
const LB=ST+2.0;
hide('#veil,#stamp,#ring,#out',LB); show('#plan,#kiPlan,#h1,#srcPlan',LB);
tl.set('#s1',{{display:'block',clipPath:'inset(0 100% 0 0)'}},LB).set('#ghost',{{textContent:'1/14'}},LB).set(cam,{{s:.55,cx:768,cy:1330}},LB)
  .set('#wc',{{attr:{{r:1100}}}},LB).set('.pv',{{opacity:0}},LB).set('#cntI',{{scale:0}},LB)
  .fromTo('#plan,#h1,.k,.badge',{{y:80}},{{y:0,duration:.3,ease:'power3.out',immediateRender:false}},LB)
  .to({{}},{{duration:.01}},DUR-.01);
tl.set('#ghost',{{textContent:'1/14'}},0);
window.__seek=t=>{{tl.seek(t,false);applyCam();
 document.getElementById('cntT').textContent=Math.round(n.m)+' MODULE';
 document.getElementById('n2v').textContent='−'+Math.round(n.a);
 document.getElementById('n5v').textContent=Math.round(n.c);
 document.getElementById('clipimg').src='clip/'+String(Math.min(151,Math.max(1,Math.round(n.f)))).padStart(4,'0')+'.jpg';
 document.getElementById('grain').setAttribute('transform',`translate(${{(Math.floor(t*30)%7)*3}},${{(Math.floor(t*30)%5)*3}})`);}};
window.__timelines=[tl]; window.DUR=DUR;
</script></body></html>'''
open('index.html','w').write(html)
