# 8 ธ.ค. 2569 (Sarit "ทำ 1–4 เลย"): ตัวเลขจริง · รีวิวใหม่ · แถบผลงานเลื่อนบนหัว · หมวดปก ภาพประกอบ
import re, pathlib
p = pathlib.Path(__file__).resolve().parents[1] / 'index.html'
s = p.read_text(encoding='utf-8')
def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old[:60], s.count(old))
    s = s.replace(old, new)

# 1) CSS: แถบตัวเลข + แถบผลงานเลื่อน
rep("  .filters{position:sticky",
"""  .stats{display:flex;flex-wrap:wrap;gap:10px 28px;margin-top:14px}
  .stats div{display:flex;align-items:baseline;gap:6px}
  .stats b{font-size:clamp(1.5rem,4vw,2rem);font-weight:700;line-height:1}
  .stats b i{font-style:normal;color:var(--accent);font-size:.7em;margin-left:2px}
  .stats span{font-size:.85rem;color:var(--muted);line-height:1.3}
  .stats a{border-bottom:1px solid var(--line)}
  .stats a:hover{border-color:var(--accent)}
  .reel{margin:16px -16px 4px;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent);mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}
  .reel-track{display:flex;gap:10px;width:max-content;animation:reel 60s linear infinite}
  .reel:hover .reel-track{animation-play-state:paused}
  .reel a{flex:0 0 auto;width:132px;aspect-ratio:4/5;border-radius:8px;overflow:hidden;border:1px solid var(--line);background:#e9f0f8}
  @media (min-width:720px){.reel a{width:168px}}
  .reel img{width:100%;height:100%;object-fit:cover}
  @keyframes reel{to{transform:translateX(-50%)}}
  .filters{position:sticky""")
rep("    .pan img,.wipe .top,.wipe-line{animation:none}",
    "    .pan img,.wipe .top,.wipe-line,.reel-track{animation:none}\n    .reel{overflow-x:auto}")

# 1) ตัวเลขจริงจากหน้าโปรไฟล์ Fastwork (8 ธ.ค. 2569: 21 ออเดอร์ · 17 ลูกค้า · 4 จ้างซ้ำ · 12 รีวิว 5.0)
U = 'https://fastwork.co/user/709jqv5b'
s = re.sub(r'    <p class="proof rise".*?</p>\n    <p class="quote rise".*?</p>\n',
f'''    <div class="stats rise" style="--d:.25s">
      <div><b>5.0<i>★</i></b><span>จาก <a href="{U}" target="_blank" rel="noopener">12 รีวิว</a><br>บน Fastwork</span></div>
      <div><b>21</b><span>ออเดอร์<br>ที่ส่งงานแล้ว</span></div>
      <div><b>4</b><span>ลูกค้า<br>กลับมาจ้างซ้ำ</span></div>
    </div>
    <p class="quote rise" style="--d:.35s">“เข้าใจงาน สุภาพ ใจเย็น และเป็นมืออาชีพ ทำงานเร็วมากแม้จะอยู่ในทามไลน์ที่ไม่มีช่องให้ผิดพลาด” <span>ผู้จ้างบน Fastwork</span></p>
REEL
''', s, count=1, flags=re.S)
assert 'REEL' in s

# 3) แถบผลงานเลื่อน (CSS ล้วน ภาพซ้ำ 2 รอบให้วนต่อเนื่อง)
items = [('print','menu_ushi.jpg','เมนูร้านสเต็ก'),('cover','cover_novel.jpg','ปกนิยายรัก'),
         ('product','pack_nuan.jpg','แพ็กเกจสกินแคร์'),('doc','doc_torok.jpg','นิตยสารท่องเที่ยว'),
         ('motion','v_motion_plan_to_house.jpg','คลิปแบบแปลนเป็นบ้าน'),('brand','brand_jedkrueng.jpg','โลโก้คาเฟ่'),
         ('print','poster_cafe.jpg','โปสเตอร์ร้านกาแฟ'),('infographic','info_03.jpg','อินโฟกราฟิก'),
         ('retouch','retouch_cake.jpg','รีทัชเค้ก'),('doc','doc_gov.jpg','รายงานประจำปี'),
         ('product','v_product_box_unfold.jpg','กล่องคลี่'),('print','poster_wine.jpg','โปสเตอร์ไวน์')]
def row(hidden):
    H = ' aria-hidden="true" tabindex="-1"'
    return ''.join('<a href="#%s"%s><img src="assets/w/%s" width="640" height="800" alt="%s" loading="lazy"></a>' % (c, H if hidden else '', f, '' if hidden else a) for c,f,a in items)
s = s.replace('REEL\n', f'    <div class="reel rise" style="--d:.4s" aria-label="ตัวอย่างผลงาน"><div class="reel-track">{row(False)}{row(True)}</div></div>\n')

# 4) หมวดใหม่ ปก ภาพประกอบ
rep('      <button data-f="print" aria-pressed="false">เมนู งานพิมพ์</button>\n',
    '      <button data-f="print" aria-pressed="false">เมนู งานพิมพ์</button>\n      <button data-f="cover" aria-pressed="false">ปก ภาพประกอบ</button>\n')
rep("magazine:'doc'};", "magazine:'doc',book:'cover',novel:'cover',illustration:'cover'};")
card = ('    <a class="card" data-cat="cover" href="assets/w/cover_novel_full.jpg" target="_blank"><div class="media pan">'
        '<img loading="lazy" src="assets/w/cover_novel_tall.jpg" width="640" height="960" alt="ปกนิยายรัก ภาพลายเส้นคู่พระนางคนละระเบียง"></div>'
        '<div class="cap"><p class="biz">นิยายรัก</p><p class="idea"><span class="nw">พระนางคนละระเบียง</span> <span class="nw">ชื่อเรื่องตัวเขียน</span></p>'
        '<p class="what">ปกนิยาย ภาพลายเส้น ไฟล์พร้อมพิมพ์</p></div></a>\n')
# วางเป็นการ์ดที่ 9 (ใบแรกที่ซ่อนจนกด "ดูทั้งหมด") ไม่เบียดผลงานเด่น 8 ใบแรก
m = list(re.finditer(r'    <a class="card', s))
s = s[:m[8].start()] + card + s[m[8].start():]

# 2) รีวิวจริง 3 อันที่มีข้อความ (ตัดชื่อเล่นออกจากรีวิว chavatvit)
s = re.sub(r'(<div class="reviews">\n).*?(    </div>\n    <a class="more")',
 r'''\1      <blockquote>เข้าใจงาน สุภาพ ใจเย็น และเป็นมืออาชีพ ทำงานเร็วมากแม้จะอยู่ในทามไลน์ที่ไม่มีช่องให้ผิดพลาด</blockquote>
      <blockquote>งานดี ละเอียด และรวดเร็ว</blockquote>
      <blockquote>สุภาพ ทำงานดี ทำงานไว ติดต่อง่ายมาก</blockquote>
\2''', s, count=1, flags=re.S)
rep('อ่านรีวิวทั้งหมดบน Fastwork</a>', 'อ่านรีวิวทั้งหมด 12 รีวิวบน Fastwork</a>')
# กดภาพในแถบ → เปลี่ยนหมวดแล้วเลื่อนไปที่แถบหมวด
rep("  fromHash(); window.addEventListener('hashchange',fromHash);", """  fromHash(); window.addEventListener('hashchange',function(){fromHash(); document.getElementById('filters').scrollIntoView({block:'start'})});""")
rep('  .reel{margin', '''  @media (max-width:560px){.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.stats div{flex-direction:column;gap:4px}.stats span br{display:none}.stats span{font-size:.8rem}}
  .quote span{white-space:nowrap}
  .reel{margin''')
p.write_text(s, encoding='utf-8')
print('ok', s.count('class="card'), 'cards')
