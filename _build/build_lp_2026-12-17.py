"""สร้างหน้าบริการ 3 หน้า (17 ธ.ค. 2569 · Sarit "ทำเลย")
company-profile.html · presentation.html · infographic.html
ที่มา: รายงาน reports/ลูกค้าไทยหาคนออกแบบนอก Fastwork.md ข้อ 3 (หน้าเว็บสตูดิโอสำหรับคำค้นที่ไม่มีใครซื้อโฆษณา)
กฎ: ปุ่มทุกปุ่มพาไปหน้าขายใน Fastwork เท่านั้น ห้ามช่องทางติดต่ออื่น · ราคา/วัน/รอบแก้ ต้องตรงกับหน้าขายจริง
ลิงก์ fastwork.co ต้องเปลี่ยนเป็น fastwork.com เมื่อ .co ปิด (แก้ที่ค่าคงที่ด้านล่างแล้วรันใหม่)
รัน: python3 -I _build/build_lp_2026-12-17.py  (จากโฟลเดอร์ 60_site)
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://sanifu-studio.github.io"
PROFILE = "https://fastwork.co/user/709jqv5b"
GIG_PRES = "https://fastwork.co/user/709jqv5b/presentation-32208593"
GIG_INFO = "https://fastwork.co/user/709jqv5b/infographics-10463361"
STATS = {"rating": "5.0", "reviews": 12, "orders": 21, "repeat": 4}  # ตรวจจากหน้าโปรไฟล์ 17 ธ.ค. 2569

PRES_PLANS = [
    dict(name="S · Presentation", price=1200, days=2, rev=2,
         items=["สไลด์ไม่เกิน 8 หน้า", "ออกแบบใหม่ตามธุรกิจ ไม่ใช้เทมเพลต", "ได้ทั้ง PDF และ PowerPoint ที่แก้เองได้"]),
    dict(name="M · Company Profile", price=3000, days=3, rev=2,
         items=["โปรไฟล์บริษัทครบเล่ม ไม่เกิน 12 หน้า", "เรียบเรียงเนื้อหาใหม่จากข้อมูลของคุณ", "กราฟและแผนภาพออกแบบขึ้นใหม่", "ได้ทั้ง PDF และ PowerPoint ที่แก้เองได้"]),
    dict(name="L · Pitch Deck", price=4900, days=5, rev=3,
         items=["เล่มใหญ่ไม่เกิน 20 หน้า", "วางลำดับเรื่องสำหรับนักลงทุน", "กราฟและแผนภาพเต็มเล่ม", "ไทยและอังกฤษในเล่มเดียว", "ได้ทั้ง PDF และ PowerPoint ที่แก้เองได้"]),
]
INFO_PLANS = [
    dict(name="S · เนื้อหาพร้อมแล้ว", price=1000, days=2, rev=2,
         items=["อินโฟกราฟิก 1 ชิ้น จากเนื้อหาที่เรียบเรียงมาแล้ว", "PNG 300 ppi, PDF เวกเตอร์ และ SVG ที่แก้ได้", "แก้ข้อความให้ฟรี 3 ครั้งภายใน 30 วัน"]),
    dict(name="M · ข้อมูลดิบ เราย่อยให้", price=2000, days=3, rev=3,
         items=["ส่งรายงาน ตารางยาว หรือผลสำรวจมาได้เลย", "เราย่อยและจัดลำดับเรื่องให้เอง", "1 ชิ้น ปรับให้ 3 ขนาด", "ไฟล์ครบเหมือนแพ็กเกจ S"]),
    dict(name="L · เล่าเป็นชุด 3 ชิ้น", price=4500, days=5, rev=3,
         items=["3 ชิ้นสไตล์เดียวกัน สำหรับอัลบั้มโซเชียลหรือหน้าเว็บ", "รวมการย่อยข้อมูลให้", "ทุกขนาดที่ต้องการ พร้อม PowerPoint"]),
]

def slides(prefix, n):
    return [(f"assets/lp/{prefix}_{i:02d}.jpg", f"{i:02d}") for i in range(1, n + 1)]

INFOS = [
    ("info_01", "ร้านกาแฟ", "ขั้นตอนจากเชอร์รี่สุกถึงถุงกาแฟ"),
    ("info_02", "คลินิก", "ขั้นตอนนัดหมาย 4 ขั้น"),
    ("info_03", "บ้าน", "5 จุดประหยัดไฟ เรียงจากที่ลดได้มากสุด"),
    ("info_04", "ร้านอาหาร", "เทียบ 3 ช่องทางขายในแผ่นเดียว"),
    ("info_05", "สินค้าอาหาร", "อ่านฉลากโภชนาการ 4 บรรทัด"),
    ("info_06", "เสื้อผ้า", "อธิบายจุดเด่นสินค้า"),
    ("info_09", "ร้านกาแฟ", "โครงสร้างต้นทุนแก้วละเท่าไร"),
    ("info_07", "งานพิมพ์", "ภาพจำลองเมื่อพิมพ์ออกมา"),
    ("info_08", "งานพิมพ์", "ภาพจำลองชุดที่ 2"),
]

PAGES = [
  dict(
    file="company-profile.html", gig=GIG_PRES, plans=PRES_PLANS, hot=1, hot_tag="แพ็กเกจของงานนี้",
    nav="Company Profile",
    title="รับทำ Company Profile ออกแบบใหม่ทั้งเล่ม แก้ต่อใน PowerPoint ได้ | Sanifu Studio",
    desc="รับทำ Company Profile และโปรไฟล์บริษัท ออกแบบใหม่ทั้งเล่ม ไม่ใช้เทมเพลต ได้ PDF พร้อมพิมพ์และ PowerPoint ที่แก้ข้อความเองได้ เริ่มต้น 3,000 บาท ไม่เกิน 12 หน้า จ้างผ่าน Fastwork มีระบบพักเงิน",
    kicker="Company Profile · โปรไฟล์บริษัท",
    h1='รับทำ <span class="nw">Company Profile</span><br><em>แก้ต่อเองได้</em> <span class="nw">ใน PowerPoint</span>',
    lead="ส่งข้อมูลที่มีอยู่มาได้เลย จะเป็นโบรชัวร์เก่า เว็บไซต์ หรือไฟล์ Word ก็ได้ เราเรียบเรียงเรื่องใหม่ ทำกราฟและตารางขึ้นใหม่ให้เข้ากับเล่ม แล้วส่งเป็น PDF พร้อมพิมพ์ และ PowerPoint ที่แก้ข้อความเองได้ทุกหน้า",
    fan=("slides", ["assets/lp/siam_03.jpg", "assets/lp/siam_02.jpg"]),
    wall=["assets/lp/siam_04.jpg","assets/lp/velara_02.jpg","assets/lp/siam_05.jpg","assets/lp/velara_04.jpg","assets/lp/velara_05.jpg","assets/lp/siam_06.jpg","assets/lp/velara_07.jpg","assets/lp/siam_08.jpg","assets/lp/siam_09.jpg","assets/lp/velara_08.jpg","assets/lp/siam_10.jpg","assets/lp/velara_09.jpg"],
    work_note="เปิดดูได้ทุกหน้า กดที่ภาพเพื่อดูเต็มจอ",
    decks=[("Siam Metalworks", "โรงงานเหล็ก · Company Profile 10 หน้า", slides("siam", 10), False),
           ("Velara", "คลินิกความงาม · Company Profile 10 หน้า", slides("velara", 10), False)],
    tiles_title="ในเล่มมักมีอะไรบ้าง",
    tiles_note="จำนวนหน้าและลำดับปรับตามข้อมูลที่ธุรกิจมีจริง",
    tiles=[("หน้าปกและแนะนำบริษัท", "ชื่อ โลโก้ และประโยคเดียวที่บอกว่าบริษัททำอะไร"),
           ("ตัวเลขที่ลูกค้าอยากรู้", "ปีที่ก่อตั้ง กำลังการผลิต จำนวนลูกค้า ทำเป็นกราฟอ่านง่าย"),
           ("สินค้าและบริการ", "จัดเป็นหมวด มีภาพและจุดเด่นสั้น ๆ ของแต่ละอย่าง"),
           ("มาตรฐานและใบรับรอง", "ISO อย. หรือรางวัล วางให้เห็นชัดในหน้าเดียว"),
           ("ขั้นตอนการทำงาน", "ลูกค้าเริ่มจ้างแล้วจะเจออะไรบ้าง ทำเป็นแผนภาพ"),
           ("ผลงานและลูกค้า", "โลโก้ลูกค้าหรือกรณีตัวอย่าง ถ้ามี"),
           ("ทีมและสาขา", "ผู้บริหาร แผนก หรือแผนที่สาขา"),
           ("ช่องทางติดต่อ", "ที่อยู่ แผนที่ และ QR code ไว้หน้าท้าย")],
    faq=[("ข้อมูลยังไม่ครบ เริ่มได้ไหม", "ได้ ส่งเท่าที่มีมาก่อน เราจะบอกว่าหน้าไหนยังขาดข้อมูลอะไร ก่อนลงมือออกแบบ"),
         ("ใช้โลโก้และสีของบริษัทได้ไหม", "ได้ ถ้ามีคู่มือแบรนด์ส่งมาด้วย ถ้าไม่มี เราเลือกสีและฟอนต์ให้เข้ากับโลโก้"),
         ("แก้ข้อความเองภายหลังได้ไหม", "ได้ ไฟล์ PowerPoint เป็นกล่องข้อความจริงทุกหน้า ไม่ใช่ภาพแปะ ฟอนต์ที่ใช้เป็นฟอนต์ใช้ฟรีเชิงพาณิชย์ และส่งไฟล์ฟอนต์ให้ติดตั้งด้วย"),
         ("เอาไปพิมพ์เป็นเล่มได้ไหม", "ได้ เราส่ง PDF ความละเอียดสำหรับพิมพ์ ถ้าบอกขนาดกระดาษก่อนเริ่ม จะตั้งระยะตัดขอบให้ด้วย"),
         ("ทำภาษาอังกฤษหรือสองภาษาได้ไหม", "ได้ ไทยและอังกฤษในเล่มเดียวอยู่ในแพ็กเกจ L หรือบอกจำนวนหน้าในแชทให้เราเสนอราคา"),
         ("เกิน 12 หน้าทำได้ไหม", "ได้ บอกจำนวนหน้าและวันที่ต้องใช้ในแชท Fastwork เราเสนอราคาให้ก่อนเริ่มงาน ราคาปรับตามปริมาณงานจริง"),
         ("จ่ายเงินอย่างไร", "จ้างผ่าน Fastwork เงินพักไว้ที่ระบบจนกว่าคุณจะกดรับงาน"),
         ("งานตัวอย่างในหน้านี้เป็นของลูกค้าจริงไหม", "ไม่ใช่ เป็นบริษัทที่เราตั้งขึ้นเพื่อแสดงแนวงาน งานของลูกค้าเราไม่นำมาเผยแพร่")],
    end_h="มีโปรไฟล์เก่าอยากทำใหม่ หรือยังไม่มีเลยก็ได้",
    end_p="ทักมาบอกจำนวนหน้ากับวันที่ต้องใช้ในแชท Fastwork แล้วเราเสนอราคาให้ก่อนเริ่ม",
    dock=("Company Profile", "เริ่มต้น ฿3,000"),
  ),
  dict(
    file="presentation.html", gig=GIG_PRES, plans=PRES_PLANS, hot=None, hot_tag="",
    nav="พรีเซนเทชั่น",
    title="รับทำพรีเซนเทชั่น สไลด์นำเสนอ และ Pitch Deck แก้ใน PowerPoint ได้ | Sanifu Studio",
    desc="รับทำพรีเซนเทชั่นและสไลด์นำเสนอ สไลด์ขายงาน สไลด์ประชุม และ Pitch Deck ระดมทุน ออกแบบใหม่ ไม่ใช้เทมเพลต ตัวเลขทำเป็นกราฟอ่านง่าย ได้ PDF และ PowerPoint ที่แก้เองได้ เริ่มต้น 1,200 บาท จ้างผ่าน Fastwork",
    kicker="พรีเซนเทชั่น · Pitch Deck",
    h1='รับทำพรีเซนเทชั่น<br>สไลด์ และ <em class="nw">Pitch Deck</em>',
    lead="สไลด์ขายงาน สไลด์ประชุม หรือเล่มขอทุน ออกแบบใหม่ตามเรื่องของคุณ ไม่ใช้เทมเพลต ตัวเลขทำเป็นกราฟที่อ่านจบในหน้าเดียว ได้ทั้ง PDF และ PowerPoint ที่แก้เองได้",
    fan=("slides", ["assets/lp/horapa_06.jpg", "assets/lp/horapa_01.jpg"]),
    wall=["assets/lp/horapa_02.jpg","assets/lp/siam_03.jpg","assets/lp/horapa_03.jpg","assets/lp/velara_03.jpg","assets/lp/horapa_04.jpg","assets/lp/siam_07.jpg","assets/lp/horapa_05.jpg","assets/lp/velara_08.jpg","assets/lp/horapa_08.jpg","assets/lp/siam_05.jpg","assets/lp/horapa_10.jpg","assets/lp/velara_06.jpg"],
    work_note="เปิดดูได้ทุกหน้า กดที่ภาพเพื่อดูเต็มจอ",
    decks=[("Horapa", "ระบบร้านอาหาร · Pitch Deck ระดมทุน 12 หน้า", slides("horapa", 12), False),
           ("หน้าตัวเลขและกราฟ", "รวมจากหลายงาน",
            [("assets/lp/siam_03.jpg", "01"), ("assets/lp/velara_03.jpg", "02"), ("assets/lp/horapa_11.jpg", "03"),
             ("assets/lp/siam_07.jpg", "04"), ("assets/lp/velara_08.jpg", "05"), ("assets/lp/horapa_09.jpg", "06")], False)],
    tiles_title="สไลด์แบบไหนที่รับ",
    tiles_note="ไม่แน่ใจว่าเข้าแบบไหน ทักมาเล่าเรื่องคร่าว ๆ ได้",
    tiles=[("สไลด์ขายงาน", "ใช้นำเสนอลูกค้าหรือยื่นฝ่ายจัดซื้อ"),
           ("Pitch Deck ระดมทุน", "เรียงเรื่องจากปัญหา ตลาด แผน และตัวเลข สำหรับนักลงทุน"),
           ("สไลด์ประชุมและรายงานผล", "สรุปตัวเลขรายเดือนหรือรายไตรมาสให้ผู้บริหารอ่านเร็ว"),
           ("สไลด์สอนและอบรม", "แบ่งเนื้อหาเป็นหน้า มีแผนภาพช่วยอธิบาย"),
           ("ปรับสไลด์เดิม", "ส่งไฟล์เก่ามา เราจัดหน้าใหม่ทั้งชุดให้อ่านง่ายขึ้น"),
           ("ไทยและอังกฤษ", "ทำภาษาเดียว หรือสองภาษาในเล่มเดียว")],
    faq=[("มีไฟล์สไลด์เดิมอยู่แล้ว ปรับให้ได้ไหม", "ได้ ส่งไฟล์เดิมมา เราจัดหน้าใหม่ทั้งชุด เนื้อหายังเป็นของคุณ"),
         ("ใช้ Google Slides หรือ Keynote ได้ไหม", "เราส่งไฟล์ PowerPoint ซึ่งเปิดใน Google Slides และ Keynote ได้ บางฟอนต์อาจต้องติดตั้งเพิ่ม เราส่งไฟล์ฟอนต์ให้ด้วย"),
         ("ต้องใช้เร็ว ทันไหม", "แพ็กเกจ S ใช้เวลา 2 วัน ถ้าต้องใช้เร็วกว่านั้น ทักถามในแชทก่อนสั่ง"),
         ("แก้ได้กี่รอบ", "S และ M แก้ได้ 2 รอบ L แก้ได้ 3 รอบ รวบสิ่งที่อยากแก้มาในรอบเดียวจะได้งานเร็วที่สุด"),
         ("เกินจำนวนหน้าในแพ็กเกจได้ไหม", "ได้ บอกจำนวนหน้าในแชท Fastwork เราเสนอราคาให้ก่อนเริ่ม ราคาปรับตามปริมาณงานจริง"),
         ("จ่ายเงินอย่างไร", "จ้างผ่าน Fastwork เงินพักไว้ที่ระบบจนกว่าคุณจะกดรับงาน"),
         ("งานตัวอย่างในหน้านี้เป็นของลูกค้าจริงไหม", "ไม่ใช่ เป็นบริษัทที่เราตั้งขึ้นเพื่อแสดงแนวงาน งานของลูกค้าเราไม่นำมาเผยแพร่")],
    end_h="ส่งสไลด์เดิมหรือเรื่องที่จะนำเสนอมาได้เลย",
    end_p="บอกจำนวนหน้าและวันที่ต้องนำเสนอในแชท Fastwork แล้วเราเสนอราคาให้ก่อนเริ่ม",
    dock=("พรีเซนเทชั่น", "เริ่มต้น ฿1,200"),
  ),
  dict(
    file="infographic.html", gig=GIG_INFO, plans=INFO_PLANS, hot=None, hot_tag="",
    nav="อินโฟกราฟิก",
    title="รับทำอินโฟกราฟิก ย่อข้อมูลยาวให้อ่านจบในภาพเดียว | Sanifu Studio",
    desc="รับทำอินโฟกราฟิก ย่อรายงาน ตาราง และผลสำรวจให้อ่านจบในภาพเดียว ใช้โพสต์ พิมพ์โปสเตอร์ หรือใส่ในเอกสาร ได้ PNG 300 ppi PDF เวกเตอร์ และ SVG ที่แก้ได้ เริ่มต้น 1,000 บาท จ้างผ่าน Fastwork",
    kicker="อินโฟกราฟิก",
    h1='รับทำอินโฟกราฟิก<br><em>ย่อข้อมูลยาว</em> <span class="nw">ให้อ่านจบในภาพเดียว</span>',
    lead="มีรายงาน ตาราง หรือผลสำรวจยาว ๆ ส่งมาได้เลย เราย่อยเรื่อง จัดลำดับ และวาดกราฟใหม่ ได้ภาพสำหรับโพสต์ พิมพ์โปสเตอร์ หรือใส่ในเอกสาร พร้อมไฟล์เวกเตอร์ที่แก้ข้อความได้",
    fan=("tall", ["assets/lp/info_01.jpg", "assets/lp/info_03.jpg", "assets/lp/info_02.jpg"]),
    wall=["assets/lp/info_01.jpg","assets/lp/info_02.jpg","assets/lp/info_03.jpg","assets/lp/info_04.jpg","assets/lp/info_05.jpg","assets/lp/info_06.jpg","assets/lp/info_09.jpg","assets/lp/info_08.jpg"],
    work_note="กดที่ภาพเพื่อดูเต็มจอ",
    decks=[("อินโฟกราฟิก 7 ชิ้น", "หลายธุรกิจ ทุกชิ้นขยายพิมพ์ได้ ท้ายแถวเป็นภาพจำลองตอนพิมพ์",
            [(f"assets/lp/{k}.jpg", (a, b)) for k, a, b in INFOS], True)],
    tiles_title="ใช้ทำอะไรได้บ้าง",
    tiles_note="ข้อมูลยังไม่ได้เรียบเรียง เลือกแพ็กเกจ M เราย่อยให้",
    tiles=[("ขั้นตอนการผลิตหรือการใช้บริการ", "เล่าเป็นลำดับ 1 2 3 ให้ลูกค้าเข้าใจในครั้งเดียว"),
           ("เทียบตัวเลือก", "เทียบราคา ช่องทาง หรือแพ็กเกจ วางข้างกันในแผ่นเดียว"),
           ("ตัวเลขและผลสำรวจ", "โครงสร้างต้นทุน ผลสำรวจ หรือรายงานประจำปี ทำเป็นกราฟ"),
           ("ข้อมูลสินค้า", "จุดเด่น วิธีใช้ หรือฉลาก สำหรับหน้าร้านออนไลน์"),
           ("โปสเตอร์ติดผนัง", "ไฟล์เวกเตอร์ ขยายพิมพ์ใหญ่แล้วยังคมชัด"),
           ("อัลบั้มโซเชียล", "เล่าเป็นชุดหลายภาพ สไตล์เดียวกันทั้งชุด")],
    faq=[("ข้อมูลเป็นภาษาอังกฤษ ทำเป็นไทยได้ไหม", "ได้ เราเรียบเรียงเป็นไทยให้ ตัวเลขยึดตามต้นฉบับ"),
         ("ตัวเลขจะผิดไหม", "เราใช้ตัวเลขตามข้อมูลที่ส่งมาเท่านั้น ไม่เติมเอง ถ้าเจอจุดที่ตัวเลขไม่ตรงกันจะถามก่อน"),
         ("ได้ไฟล์อะไรบ้าง", "PNG 300 ppi สำหรับโพสต์และพิมพ์ PDF เวกเตอร์ และ SVG ที่แก้ข้อความได้ แพ็กเกจ L ได้ PowerPoint ด้วย"),
         ("ต้องการหลายขนาด ทั้งโพสต์และสตอรี่", "แพ็กเกจ M ปรับให้ 3 ขนาด แพ็กเกจ L ทำทุกขนาดที่ต้องการ"),
         ("แก้ภายหลังได้ไหม", "แพ็กเกจ S แก้ข้อความให้ฟรี 3 ครั้งภายใน 30 วัน และไฟล์ SVG แก้เองได้"),
         ("จ่ายเงินอย่างไร", "จ้างผ่าน Fastwork เงินพักไว้ที่ระบบจนกว่าคุณจะกดรับงาน"),
         ("งานตัวอย่างในหน้านี้เป็นของลูกค้าจริงไหม", "ไม่ใช่ เป็นร้านและธุรกิจที่เราตั้งขึ้นเพื่อแสดงแนวงาน งานของลูกค้าเราไม่นำมาเผยแพร่")],
    end_h="ส่งข้อมูลที่อยากทำเป็นภาพมาได้เลย",
    end_p="บอกว่าจะเอาไปใช้ที่ไหน และมีข้อมูลแค่ไหน ในแชท Fastwork แล้วเราแนะนำแพ็กเกจให้",
    dock=("อินโฟกราฟิก", "เริ่มต้น ฿1,000"),
  ),
]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai:wght@400;600;700'
         '&family=Noto+Sans+Thai+Looped:wght@600;800&family=Bricolage+Grotesque:opsz,wght@12..96,500;800&display=swap" rel="stylesheet">')

e = html.escape

def money(n):
    return f"{n:,}"

def page(p):
    url = f"{SITE}/{p['file']}"
    nav = "".join(
        f'<a href="{q["file"]}"' + (' aria-current="page"' if q is p else "") + f'>{q["nav"]}</a>'
        for q in PAGES)
    fan_kind, fan_imgs = p["fan"]
    W, H = (1280, 720) if fan_kind == "slides" else (933, 1400)
    cls = ["f", "b", "c"]
    stage = "".join(f'<img class="{cls[i]}" src="{s}" alt="" width="{W}" height="{H}"' + (' fetchpriority="high"' if i == 0 else "") + ">"
                    for i, s in enumerate(fan_imgs))
    wall = "".join(f'<img src="{s}" alt="ตัวอย่างงาน" width="{W}" height="{H}" loading="lazy">' for s in p["wall"])
    quote = ('<figure class="quote"><div class="stars">★★★★★</div><blockquote>เข้าใจงาน สุภาพ ใจเย็น และเป็นมืออาชีพ '
             'ทำงานเร็วมากแม้จะอยู่ในทามไลน์ที่ไม่มีช่องให้ผิดพลาด</blockquote>'
             f'<figcaption>ผู้จ้างบน Fastwork · <a href="{PROFILE}" rel="noopener">อ่านทั้ง {STATS["reviews"]} รีวิว</a></figcaption></figure>')
    decks = ""
    for di, (name, sub, items, tall) in enumerate(p["decks"]):
        figs = ""
        for src, cap in items:
            w, h = (933, 1400) if tall else (1280, 720)
            if src.endswith(("info_07.jpg", "info_08.jpg")):
                w, h = 1400, 1400
            if tall:
                a, b = cap
                alt = f"อินโฟกราฟิก {a} {b}"
                capx = f"{e(a)}<small>{e(b)}</small>"
            else:
                alt = f"{name} หน้า {cap}"
                capx = cap
            figs += (f'<figure><img src="{src}" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy">'
                     f'<figcaption>{capx}</figcaption></figure>')
        decks += (f'<div class="deck"><div class="deck-head"><h3>{e(name)}</h3><span>{e(sub)}</span>'
                  f'<div class="ctl"><button type="button" data-go="-1" aria-label="เลื่อนซ้าย">‹</button>'
                  f'<button type="button" data-go="1" aria-label="เลื่อนขวา">›</button></div></div>'
                  f'<div class="strip{" tall" if tall else ""}">{figs}</div></div>')
    tiles = "".join(f'<div class="tile"><span class="num">{i:02d}</span><b>{e(t)}</b><p>{e(d)}</p></div>'
                    for i, (t, d) in enumerate(p["tiles"], 1))
    plans = ""
    for i, pl in enumerate(p["plans"]):
        hot = i == p["hot"]
        lis = "".join(f"<li>{e(x)}</li>" for x in pl["items"])
        plans += (f'<div class="plan{" hot" if hot else ""}"' + (f' data-tag="{e(p["hot_tag"])}"' if hot else "") + ">"
                  f'<h3>{e(pl["name"])}</h3>'
                  f'<div class="price"><b>฿{money(pl["price"])}</b><span>ต่องาน</span></div>'
                  f'<div class="meta">ระยะเวลา {pl["days"]} วัน · แก้ได้ {pl["rev"]} รอบ</div>'
                  f'<ul>{lis}</ul>'
                  f'<a class="btn {"btn-main" if hot or p["hot"] is None and i == 0 else "btn-line"}" href="{p["gig"]}" rel="noopener">เลือกแพ็กเกจนี้ใน Fastwork</a></div>')
    steps = [("ทักในแชท Fastwork", "บอกว่าจะใช้ทำอะไร ประมาณกี่หน้าหรือกี่ชิ้น และต้องใช้วันไหน"),
             ("ส่งข้อมูลที่มี", "ไฟล์เดิม โบรชัวร์ เว็บไซต์ ตาราง หรือรูปถ่าย ไม่ต้องจัดมาก่อน"),
             ("ยืนยันลำดับเรื่อง", "เราเรียงเนื้อหาให้ดูก่อน ตกลงกันแล้วค่อยลงมือออกแบบ"),
             ("ดูร่างแรกและแก้", "ส่งตามระยะเวลาของแพ็กเกจ รวบสิ่งที่อยากแก้มาในรอบเดียว"),
             ("รับไฟล์", "ไฟล์พร้อมใช้ ไฟล์ที่แก้เองได้ และฟอนต์ที่ใช้ ลิขสิทธิ์งานเป็นของคุณ")]
    steps_html = "".join(f'<div class="step"><b>{e(t)}</b><p>{e(d)}</p></div>' for t, d in steps)
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in p["faq"])
    more = "".join(f'<a href="{q["file"]}"><b>{q["nav"]}</b><span>{e(q["dock"][1])}</span></a>'
                   for q in PAGES if q is not p)
    more += '<a href="./"><b>ผลงานทั้งหมด</b><span>เมนู งานพิมพ์ จัดเล่ม คลิป</span></a>'
    prices = [pl["price"] for pl in p["plans"]]
    ld = [{
        "@context": "https://schema.org", "@type": "Service",
        "name": p["title"].split(" | ")[0], "description": p["desc"], "url": url,
        "areaServed": "TH", "inLanguage": "th",
        "provider": {"@type": "Organization", "name": "Sanifu Studio", "url": SITE + "/"},
        "offers": {"@type": "AggregateOffer", "priceCurrency": "THB", "lowPrice": min(prices),
                   "highPrice": max(prices), "offerCount": len(prices), "url": p["gig"]},
    }, {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                       for q, a in p["faq"]],
    }]
    og = p["fan"][1][0]
    return f"""<!doctype html>
<!-- สร้างจาก _build/build_lp_2026-12-17.py ห้ามแก้ไฟล์นี้ตรง ๆ · ปุ่มทุกปุ่มไป Fastwork เท่านั้น -->
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(p["title"])}</title>
<meta name="description" content="{e(p["desc"])}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(p["title"])}">
<meta property="og:description" content="{e(p["desc"])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{og}">
<meta property="og:locale" content="th_TH">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/favicon-180.png">
<meta name="theme-color" content="#ffffff">
{FONTS}
<link rel="stylesheet" href="assets/lp/lp.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header><div class="wrap bar">
  <a class="logo" href="./" aria-label="Sanifu Studio หน้าแรก"><img src="assets/logo_onlight.svg" alt="Sanifu" width="94" height="26"></a>
  <nav aria-label="บริการ">{nav}</nav>
  <a class="btn btn-main" href="{p["gig"]}" rel="noopener">จ้างผ่าน Fastwork</a>
</div></header>
<main>
<div class="heroband"><div class="wrap hero">
  <div class="h-top">
    <span class="kicker">{e(p["kicker"])}</span>
    <h1>{p["h1"]}</h1>
  </div>
  <div class="stage {fan_kind}" aria-hidden="true">{stage}</div>
  <div class="h-bot">
    <p class="lead">{e(p["lead"])}</p>
    <div class="actions">
      <a class="btn btn-main" href="{p["gig"]}" rel="noopener">ดูหน้าขายบน Fastwork</a>
      <a class="btn btn-line" href="#work">ดูตัวอย่างงาน</a>
    </div>
    <div class="stats">
      <div class="stat"><b>{STATS["rating"]}<i>★</i></b><span>จาก <a href="{PROFILE}" rel="noopener">{STATS["reviews"]} รีวิว</a><br>บน Fastwork</span></div>
      <div class="stat"><b>{STATS["orders"]}</b><span>ออเดอร์<br>ที่ส่งงานแล้ว</span></div>
      <div class="stat"><b>{STATS["repeat"]}</b><span>ลูกค้า<br>กลับมาจ้างซ้ำ</span></div>
    </div>
  </div>
</div></div>
<div class="wallband"><div class="wall {fan_kind}">{wall}</div><p class="wall-note">กดที่ภาพเพื่อดูเต็มจอ · เลื่อนลงไปดูทั้งเล่ม</p></div>

<section class="alt" id="work"><div class="wrap">
  <div class="sh"><h2><span class="num">01</span>ตัวอย่างงาน</h2><p>{e(p["work_note"])}</p></div>
  {decks}
</div></section>

<section><div class="wrap">
  <div class="sh"><h2><span class="num">02</span>{e(p["tiles_title"])}</h2><p>{e(p["tiles_note"])}</p></div>
  <div class="tiles n{len(p["tiles"])}">{tiles}</div>
</div></section>

<section class="alt" id="price"><div class="wrap">
  <div class="sh"><h2><span class="num">03</span>ราคา</h2><p>ราคาเดียวกับหน้าขายบน Fastwork งานที่ใหญ่กว่าแพ็กเกจ บอกในแชทแล้วเราเสนอราคาให้ก่อนเริ่ม</p></div>
  <div class="plans">{plans}</div>
</div></section>

<section><div class="wrap">
  <div class="sh"><h2><span class="num">04</span>ขั้นตอน</h2><p>คุยและจ่ายเงินผ่าน Fastwork ทั้งหมด เงินพักไว้ที่ระบบจนกว่าคุณจะกดรับงาน</p></div>
  <div class="steps">{steps_html}</div>
</div></section>

<section class="alt"><div class="wrap faqgrid">
  <div class="faqside"><div class="sh"><h2><span class="num">05</span>คำถามที่พบบ่อย</h2><p>ไม่เจอคำตอบที่ต้องการ ถามในแชท Fastwork ได้เลย</p></div>{quote}</div>
  <div class="faq">{faq}</div>
</div></section>

<section><div class="wrap">
  <div class="end">
    <div><h2>{e(p["end_h"])}</h2><p>{e(p["end_p"])}</p></div>
    <div class="actions"><a class="btn btn-main" href="{p["gig"]}" rel="noopener">จ้างผ่าน Fastwork</a>
    <a class="btn btn-line" href="{PROFILE}" rel="noopener">อ่านรีวิว</a></div>
  </div>
  <div class="more">{more}</div>
</div></section>
</main>
<footer><div class="wrap">© 2569 Sanifu Studio · ผลงานในหน้านี้ทำขึ้นเพื่อแสดงแนวงาน · รับงานผ่าน Fastwork</div></footer>
<div class="dock"><div><b>{e(p["dock"][0])}</b>{e(p["dock"][1])}</div><a class="btn btn-main" href="{p["gig"]}" rel="noopener">จ้างผ่าน Fastwork</a></div>
<dialog class="zoom" id="zoom"><form method="dialog"><button aria-label="ปิด">×</button></form><img alt=""></dialog>
<script>
(function(){{
  var d=document.getElementById('zoom'),im=d.querySelector('img');
  document.querySelectorAll('.strip img, .wall img').forEach(function(i){{
    i.addEventListener('click',function(){{if(!d.showModal)return;im.src=i.src;im.alt=i.alt;d.showModal();}});
  }});
  d.addEventListener('click',function(ev){{if(ev.target===d)d.close();}});
  document.querySelectorAll('.deck').forEach(function(k){{
    var s=k.querySelector('.strip');
    k.querySelectorAll('[data-go]').forEach(function(b){{
      b.addEventListener('click',function(){{s.scrollBy({{left:+b.dataset.go*s.clientWidth*.85,behavior:'smooth'}});}});
    }});
  }});
}})();
</script>
</body>
</html>
"""

def main():
    for p in PAGES:
        out = os.path.join(ROOT, p["file"])
        open(out, "w", encoding="utf-8").write(page(p))
        print("wrote", p["file"])
    urls = ["", "company-profile.html", "presentation.html", "infographic.html"]
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{SITE}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sm)
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print("wrote sitemap.xml robots.txt")

if __name__ == "__main__":
    main()
