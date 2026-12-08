# 8 ธ.ค. 2569 รอบ 2 (Sarit "การจัดวางยังดู ai ไปหน่อย จะใส่ลูกเล่นแบบตัวอย่างที่เปิดเมื่อสักครู่เพิ่มเติมได้ไหม")
# หัวเว็บใหม่: ซ้ายหัวใหญ่ฟอนต์หัวกลม + ตัวเลข · ขวาโลโก้ S ทำจากจุด เลื่อนเมาส์เขี่ยได้ แตะแล้วจุดกระจายเป็นรูปถัดไป
# สลับจุด/อักษรไทย · หัวข้อส่วนมีเลข 01–04 ตัวโปร่ง
import re, pathlib
p = pathlib.Path(__file__).resolve().parents[1] / 'index.html'
s = p.read_text(encoding='utf-8')
def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old[:70], s.count(old))
    s = s.replace(old, new)

rep('family=IBM+Plex+Sans+Thai:wght@400;600;700&display=swap',
    'family=IBM+Plex+Sans+Thai:wght@400;600;700&family=Noto+Sans+Thai+Looped:wght@600;800&family=Bricolage+Grotesque:opsz,wght@12..96,500;800&display=swap')

rep('  .intro{padding:18px 0 10px}\n', '')
rep("  h1{font-size:clamp(1.45rem,4.2vw,2.1rem);line-height:1.3;font-weight:700;max-width:760px}",
"""  .hero{display:grid;gap:18px;padding:24px 0 8px;align-items:center}
  @media (min-width:900px){.hero{grid-template-columns:1.12fr .88fr;gap:36px;padding:40px 0 14px}}
  .eyebrow{display:flex;align-items:center;gap:10px;font-family:'Bricolage Grotesque',sans-serif;font-weight:500;font-size:.78rem;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
  .eyebrow::before{content:"";width:28px;height:2px;background:var(--accent)}
  .eyebrow span{font-family:'IBM Plex Sans Thai',sans-serif;letter-spacing:0;text-transform:none;font-size:.86rem}
  .hero .stats{margin-top:22px}
  h1{font-family:'Noto Sans Thai Looped','IBM Plex Sans Thai',sans-serif;font-size:clamp(1.85rem,5.2vw,3.25rem);line-height:1.2;font-weight:800;letter-spacing:-.01em;margin-top:12px;max-width:640px}
  h1 em{font-style:normal;color:var(--accent);background:linear-gradient(transparent 72%,#fbd3dc 72%)}
  .art{position:relative;margin:0;aspect-ratio:1/1;max-height:470px;width:100%;border:1px solid var(--line);border-radius:16px;overflow:hidden;
    background:radial-gradient(circle at 50% 45%,#fff 0,#f1f6fc 62%,#e8f0f9 100%);cursor:crosshair}
  @media (max-width:899px){.art{aspect-ratio:5/4;max-height:340px}}
  .art canvas{position:absolute;inset:0;width:100%;height:100%;touch-action:pan-y}
  .art-tag{position:absolute;left:14px;top:12px;font-family:'Bricolage Grotesque','IBM Plex Sans Thai',sans-serif;font-size:.78rem;font-weight:500;letter-spacing:.08em;color:var(--ink);background:rgba(255,255,255,.8);padding:2px 8px;border-radius:6px}
  .art-ui{position:absolute;left:12px;right:12px;bottom:10px;display:flex;justify-content:space-between;align-items:center;gap:8px;font-size:.74rem;color:var(--muted);pointer-events:none}
  .art-ui span:first-child{background:rgba(255,255,255,.8);padding:2px 8px;border-radius:6px}
  .modes{display:flex;gap:4px;pointer-events:auto}
  .modes button{font:inherit;font-size:.74rem;color:var(--ink);background:#fff;border:1px solid var(--line);border-radius:99px;padding:3px 11px;cursor:pointer}
  .modes button[aria-pressed="true"]{background:var(--ink);border-color:var(--ink);color:#fff}
  h2 .num{display:inline-block;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:1.55em;line-height:1;color:transparent;-webkit-text-stroke:1.2px var(--ink);margin-right:10px;vertical-align:-.08em}
  .work-head{padding:22px 0 0}
  .work-head h2{margin-bottom:4px}""")
rep("  .stats b{font-size:clamp(1.5rem,4vw,2rem);font-weight:700;line-height:1}",
    "  .stats b{font-family:'Bricolage Grotesque',sans-serif;font-size:clamp(1.6rem,4vw,2.2rem);font-weight:800;line-height:1}\n  @media (min-width:561px){.stats div+div{border-left:1px solid var(--line);padding-left:24px}}")
rep("  .quote{margin-top:4px;font-size:.95rem}", "  .quote{margin-top:14px;font-size:.95rem;max-width:620px}")

# หัวเว็บ
m = re.search(r'  <div class="intro">\n    <h1.*?</h1>\n(    <div class="stats.*?</p>\n)(    <div class="reel.*?\n)  </div>\n', s, flags=re.S)
assert m
stats_quote, reel = m.group(1), m.group(2)
hero = f'''  <section class="hero">
    <div>
      <p class="eyebrow rise" style="--d:.02s">Sanifu Studio <span>ออกแบบ จัดเล่ม คลิปสั้น</span></p>
      <h1 class="rise" style="--d:.08s"><span class="nw">งานออกแบบและคลิปสั้น</span> <span class="nw">สำหรับร้านค้าและธุรกิจ</span> <span class="nw">ส่งไฟล์ที่<em>แก้ต่อได้</em>ทุกงาน</span></h1>
{stats_quote.replace(chr(10)+'    ', chr(10)+'      ').replace('    <div class="stats', '      <div class="stats', 1)}    </div>
    <figure class="art rise" id="art" style="--d:.2s">
      <canvas id="dots" role="img" aria-label="โลโก้ Sanifu ทำจากจุด"></canvas>
      <span class="art-tag" id="artTag">S · Sanifu</span>
      <div class="art-ui"><span id="artHint">เลื่อนเมาส์ผ่านเพื่อเขี่ยจุด · คลิกเพื่อเปลี่ยนรูป</span><span class="modes"><button type="button" data-m="dot" aria-pressed="true">จุด</button><button type="button" data-m="thai" aria-pressed="false">ก ข ค</button></span></div>
    </figure>
  </section>
{reel}
  <div class="work-head"><h2><span class="num">01</span>ผลงาน</h2></div>
'''
s = s[:m.start()] + hero + s[m.end():]

rep('<h2><span class="nw">ลากดูก่อน/หลัง:</span>', '<h2><span class="num">02</span><span class="nw">ลากดูก่อน/หลัง:</span>')
rep('<h2><span class="nw">ผู้จ้างบน Fastwork</span>', '<h2><span class="num">03</span><span class="nw">ผู้จ้างบน Fastwork</span>')
rep('<h2>จ้างงานอย่างไร</h2>', '<h2><span class="num">04</span>จ้างงานอย่างไร</h2>')

js = r'''<script>
/* โลโก้ S ทำจากจุด: เลื่อนเมาส์ผ่านแล้วจุดหลบ · คลิก/แตะแล้วจุดกระจายเป็นรูปถัดไป · สลับจุดกับอักษรไทย */
(function(){
  var cv=document.getElementById('dots'); if(!cv||!cv.getContext) return;
  var art=document.getElementById('art'), tag=document.getElementById('artTag'), ctx=cv.getContext('2d');
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(matchMedia('(hover: none)').matches) document.getElementById('artHint').textContent='แตะเพื่อเปลี่ยนรูป';
  var DPR=Math.min(2,window.devicePixelRatio||1), W=0, H=0, P=[], mode='dot', cur=0, run=false, last=0;
  var mouse={x:-1e5,y:-1e5};
  var PAL=['#3FB6A8','#3FB6A8','#3FB6A8','#3FB6A8','#2fa294','#14213d','#14213d','#e63956'];
  var TH='กขคฆงจฉชซญฎฏฐฑฒณดตถทธนบปผฝพฟภมยรลวศษสหฬอฮ';
  var S1=new Path2D('M126 137L10 137L10 16C10 12.69 12.69 10 16 10L184 10C187.31 10 190 12.69 190 16L190 41L74 41Q59.5 41 49.25 51.25Q39 61.5 39 76Q39 90.5 49.25 100.75Q59.5 111 74 111L126 111Q131.38 111 135.19 114.81Q139 118.62 139 124Q139 129.38 135.19 133.19Q131.38 137 126 137Z');
  var S2=new Path2D('M10 184L10 159L126 159Q140.5 159 150.75 148.75Q161 138.5 161 124Q161 109.5 150.75 99.25Q140.5 89 126 89L74 89Q68.62 89 64.81 85.19Q61 81.38 61 76Q61 70.62 64.81 66.81Q68.62 63 74 63L190 63L190 184C190 187.31 187.31 190 184 190L16 190C12.69 190 10 187.31 10 184Z');
  function star(g){g.beginPath();for(var i=0;i<10;i++){var r=i%2?38:92,a=-Math.PI/2+i*Math.PI/5;g.lineTo(100+r*Math.cos(a),104+r*Math.sin(a))}g.closePath();g.fill()}
  var SHAPES=[
    {tag:'S · Sanifu',draw:function(g){g.translate(-10,-10);g.fill(S1);g.fill(S2)}},
    {tag:'▶ คลิปสั้น โมชัน',draw:function(g){g.beginPath();g.moveTo(42,14);g.lineTo(178,100);g.lineTo(42,186);g.closePath();g.fill()}},
    {tag:'เอกสาร งานพิมพ์',draw:function(g){g.beginPath();g.moveTo(34,6);g.lineTo(134,6);g.lineTo(170,42);g.lineTo(170,194);g.lineTo(34,194);g.closePath();g.fill();
      g.globalCompositeOperation='destination-out';[60,84,108,132,156].forEach(function(y,i){g.fillRect(56,y,i===4?60:92,9)});g.fillRect(134,6,40,40)}},
    {tag:'★ 5.0 จาก 12 รีวิว',draw:star}
  ];
  function targets(k){
    var oc=document.createElement('canvas'); oc.width=W; oc.height=H; var g=oc.getContext('2d');
    var sc=Math.min(W,H)*0.7/200; g.setTransform(sc,0,0,sc,(W-200*sc)/2,(H-200*sc)/2-H*0.02); g.fillStyle='#000'; SHAPES[k].draw(g);
    var d=g.getImageData(0,0,W,H).data, F=0, T=[];
    for(var q=3;q<d.length;q+=16)if(d[q]>128)F+=4;
    var st=Math.max(2,Math.sqrt(F/P.length));
    for(var y=st/2;y<H;y+=st)for(var x=st/2;x<W;x+=st){var o=((y|0)*W+(x|0))*4+3;if(d[o]>128)T.push([x,y])}
    for(var i=T.length-1;i>0;i--){var j=Math.random()*(i+1)|0,t=T[i];T[i]=T[j];T[j]=t}
    return T;
  }
  function assign(k){var T=targets(k);P.forEach(function(p,i){var t=T[i%T.length];p.tx=t[0];p.ty=t[1]});tag.textContent=SHAPES[k].tag}
  function size(){
    var r=art.getBoundingClientRect(); if(!r.width) return;
    W=cv.width=Math.round(r.width*DPR); H=cv.height=Math.round(r.height*DPR);
    var N=Math.round(Math.min(2600,Math.max(900,r.width*r.height/85)));
    while(P.length<N)P.push({x:Math.random()*W,y:Math.random()*H,vx:0,vy:0,c:PAL[Math.random()*PAL.length|0],ch:TH[Math.random()*TH.length|0]});
    P.length=N; assign(cur); if(reduce){P.forEach(function(p){p.x=p.tx;p.y=p.ty});draw()}
  }
  function draw(){
    ctx.clearRect(0,0,W,H);
    var s=Math.max(2,Math.round(3*DPR));
    if(mode==='thai'){ctx.font='800 '+(10*DPR)+'px "Noto Sans Thai Looped","IBM Plex Sans Thai",sans-serif';ctx.textAlign='center';ctx.textBaseline='middle'}
    for(var i=0;i<P.length;i++){var p=P[i];ctx.fillStyle=p.c;if(mode==='thai')ctx.fillText(p.ch,p.x,p.y);else ctx.fillRect(p.x-s/2,p.y-s/2,s,s)}
  }
  function step(){
    var R=70*DPR,R2=R*R;
    for(var i=0;i<P.length;i++){var p=P[i];
      p.vx+=(p.tx-p.x)*0.045; p.vy+=(p.ty-p.y)*0.045;
      var dx=p.x-mouse.x,dy=p.y-mouse.y,d2=dx*dx+dy*dy;
      if(d2<R2&&d2>0.01){var d=Math.sqrt(d2),f=(1-d/R)*7*DPR;p.vx+=dx/d*f;p.vy+=dy/d*f}
      p.vx*=0.84; p.vy*=0.84; p.x+=p.vx; p.y+=p.vy}
  }
  function loop(t){if(!run)return; step(); draw();
    if(!art.matches(':hover')&&t-last>5200){next(false)} requestAnimationFrame(loop)}
  function next(burst){cur=(cur+1)%SHAPES.length; last=performance.now();
    if(burst)P.forEach(function(p){var a=Math.random()*6.283,v=(6+Math.random()*16)*DPR;p.vx+=Math.cos(a)*v;p.vy+=Math.sin(a)*v});
    assign(cur); if(reduce){P.forEach(function(p){p.x=p.tx;p.y=p.ty});draw()}}
  function pos(e){var r=cv.getBoundingClientRect();mouse.x=(e.clientX-r.left)*DPR;mouse.y=(e.clientY-r.top)*DPR}
  cv.addEventListener('pointermove',pos);
  cv.addEventListener('pointerleave',function(){mouse.x=mouse.y=-1e5});
  cv.addEventListener('click',function(e){pos(e);next(true)});
  [].forEach.call(document.querySelectorAll('.modes button'),function(b){b.addEventListener('click',function(){
    mode=b.dataset.m;[].forEach.call(document.querySelectorAll('.modes button'),function(x){x.setAttribute('aria-pressed',x===b)}); if(reduce)draw()})});
  size(); last=performance.now();
  if('ResizeObserver' in window) new ResizeObserver(size).observe(art); else window.addEventListener('resize',size);
  if(!reduce){
    var io=new IntersectionObserver(function(es){var v=es[0].isIntersecting;if(v&&!run){run=true;requestAnimationFrame(loop)}else if(!v)run=false});
    io.observe(art);
  }
})();
</script>
</body>'''
rep('</body>', js)
p.write_text(s, encoding='utf-8')
print('ok')
