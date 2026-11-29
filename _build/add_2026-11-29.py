# -*- coding: utf-8 -*-
"""Add 3 document-layout cards (R1 gov annual report, R2 56-1 One Report, ตรอก magazine) + new filter "doc".
Sarit 29 Nov 2026: "รอขึ้นทีเดียวเลย อัพเดทขึ้น url sanifu ด้วยนะ". Run from 60_site/ with a PIL python."""
import io, os, re, shutil
from PIL import Image

FW = os.path.abspath('..')
P = os.path.join(FW, '30_offer/portfolio')
DOC = os.path.join(P, 'doc_layout_series_2026-11-29/final_r3')
MAG = os.path.join(P, 'magazine_editorial_2026-11-29')

def card_img(src, out, cx=0.5, cy=0.5, zoom=1.0):
    im = Image.open(src).convert('RGB')
    W, H = im.size
    h = int(H / zoom); w = int(h * 4 / 5)
    if w > W: w = W; h = int(w * 5 / 4)
    x = int(max(0, min(W - w, cx * W - w / 2))); y = int(max(0, min(H - h, cy * H - h / 2)))
    im.crop((x, y, x + w, y + h)).resize((640, 800), Image.LANCZOS).save(out, quality=86, optimize=True, progressive=True)

def stack(srcs, out, width=1600):
    ims = [Image.open(s).convert('RGB') for s in srcs]
    ims = [i.resize((width, int(i.height * width / i.width)), Image.LANCZOS) for i in ims]
    gap = 24
    canvas = Image.new('RGB', (width, sum(i.height for i in ims) + gap * (len(ims) - 1)), (238, 236, 232))
    y = 0
    for i in ims:
        canvas.paste(i, (0, y)); y += i.height + gap
    canvas.save(out, quality=84, optimize=True, progressive=True)

# assets
shutil.copy(os.path.join(DOC, 'R1_annual_report_2569_screen.pdf'), 'assets/doc_annual_report_gov.pdf')
shutil.copy(os.path.join(DOC, 'R2_one_report_2569_screen.pdf'), 'assets/doc_one_report_561.pdf')
card_img(os.path.join(DOC, 'R1_mockup_cover.jpg'), 'assets/w/doc_gov.jpg', cx=0.53, cy=0.55, zoom=1.0)
card_img(os.path.join(DOC, 'R2_mockup_covers.jpg'), 'assets/w/doc_561.jpg', cx=0.5, cy=0.5, zoom=1.0)
card_img(os.path.join(MAG, 'mockup_36-37_r2/torok_mockup_spread_36-37.jpg'), 'assets/w/doc_torok.jpg', cx=0.42, cy=0.5, zoom=1.25)
stack([os.path.join(MAG, 'final_r3/spread_02-03.jpg'), os.path.join(MAG, 'final/spread_08-09.jpg'),
       os.path.join(MAG, 'final/spread_36-37.jpg')], 'assets/w/doc_torok_full.jpg')

def card(href, img, alt, biz, idea, what):
    nw = lambda t: ' '.join('<span class="nw">%s</span>' % p for p in t.split('|'))
    return (u'    <a class="card" data-cat="doc" href="%s" target="_blank"><div class="media"><img src="%s" width="640" height="800" alt="%s"></div>'
            u'<div class="cap"><p class="biz">%s</p><p class="idea">%s</p><p class="what">%s</p></div></a>\n') % (href, img, alt, biz, nw(idea), nw(what))

CARDS = (card('assets/doc_annual_report_gov.pdf', 'assets/w/doc_gov.jpg', u'รายงานประจำปีหน่วยงานรัฐ',
              u'หน่วยงานรัฐ', u'ตัวชี้วัดทุกตัว|เทียบเป้าในหน้าเดียว', u'รายงานประจำปี|12 หน้า|จัดใน InDesign') +
         card('assets/doc_one_report_561.pdf', 'assets/w/doc_561.jpg', u'แบบ 56-1 One Report บริษัทจดทะเบียน',
              u'บริษัทจดทะเบียน', u'งบการเงิน 3 ปี|อ่านจบในหน้าเดียว', u'แบบ 56-1|One Report|10 หน้า') +
         card('assets/w/doc_torok_full.jpg', 'assets/w/doc_torok.jpg', u'นิตยสารท่องเที่ยว เยาวราช',
              u'นิตยสารท่องเที่ยว', u'เยาวราชตอนค่ำ|เล่าด้วยภาพเต็มหน้า', u'จัดหน้านิตยสาร|3 สเปรด'))

s = io.open('index.html', encoding='utf-8').read()
assert 'data-cat="doc"' not in s
# filter button after print
s = s.replace(u'<button data-f="print" aria-pressed="false">เมนู งานพิมพ์</button>\n',
              u'<button data-f="print" aria-pressed="false">เมนู งานพิมพ์</button>\n      <button data-f="doc" aria-pressed="false">จัดรูปเล่ม รายงาน</button>\n', 1)
assert 'data-f="doc"' in s
s = s.replace("menu:'print'}", "menu:'print',report:'doc',annual:'doc',magazine:'doc'}", 1)
assert "report:'doc'" in s
# insert after the 3rd card (house, NETT, molu) so the set shows in the first screen
cards = list(re.finditer(r'[ \t]*<a class="card[^>]*>.*?</a>\n', s, re.S))
s = s[:cards[2].end()] + CARDS + s[cards[2].end():]
# only the first 8 cards animate in
cards = list(re.finditer(r'<a class="card[^"]*"( style="[^"]*")?', s))
for i, m in reversed(list(enumerate(cards))):
    s = s[:m.start()] + ('<a class="card rise" style="--d:%.2fs"' % (.5 + i * .07) if i < 8 else '<a class="card"') + s[m.end():]
io.open('index.html', 'w', encoding='utf-8').write(s)
print('cards', len(cards))
