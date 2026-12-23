"""
BIL4123 — Moth-Flame Optimization (MFO)
17 Slaytlik Google Slides Batch JSON ve Gorsel Yerlesim Plani Uretici
Kanvas: 720 x 405 pt (16:9) | Tema: Akademik Gece & Alev (Night & Flame)
"""
from __future__ import annotations

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "gorseller"
MANIFEST = json.loads((IMG_DIR / "manifest.json").read_text(encoding="utf-8"))
SIM = MANIFEST["simulation"]

# Renkler
DARK_BG = "#0F172A"
DARK_CARD = "#1E293B"
DARK_CARD_ALT = "#162235"
DARK_BORDER = "#334155"
LIGHT_BG = "#F8FAFC"
WHITE = "#FFFFFF"
BORDER = "#CBD5E1"
FLAME = "#E85D04"
FLAME_BRIGHT = "#F97316"
FLAME_TINT = "#FFF7ED"
AMBER = "#F59E0B"
GOLD = "#FBBF24"
BLUE = "#0284C7"
BLUE_TINT = "#F0F9FF"
SKY = "#38BDF8"
NAVY = "#1E3A5F"
GREEN = "#15803D"
GREEN_TINT = "#F0FDF4"
RED_TINT = "#FEF2F2"
RED = "#B91C1C"
TEXT_DARK = "#0F172A"
TEXT_BODY = "#334155"
TEXT_MUTED = "#64748B"
TEXT_LIGHT = "#F8FAFC"
TEXT_LIGHT_MUTED = "#CBD5E1"

FONT_HEAD = "Montserrat"
FONT_BODY = "Open Sans"
FONT_MONO = "Roboto Mono"

TOTAL_SLIDES = 17
ops: list[dict] = []
img_plan: list[dict] = []


def fit_image(slide_key: str, filename: str, bx: float, by: float, bw: float, bh: float) -> dict:
    """En-boy oranini bozmadan gorseli verilen kutunun icine ortalayarak sigdirir."""
    info = MANIFEST["images"][filename]
    ar = info["aspect_ratio"]
    box_ar = bw / bh
    if ar >= box_ar:
        w = bw
        h = bw / ar
    else:
        h = bh
        w = bh * ar
    x = bx + (bw - w) / 2.0
    y = by + (bh - h) / 2.0
    rec = {
        "slide_key": slide_key,
        "file": str((IMG_DIR / filename).resolve()),
        "x": round(x, 2),
        "y": round(y, 2),
        "width": round(w, 2),
        "height": round(h, 2),
    }
    img_plan.append(rec)
    return rec


def add_rect(slide, x, y, w, h, fill, outline=None, outline_w=0.0):
    op = {
        "op": "add-shape",
        "slide": slide,
        "shape_type": "RECTANGLE",
        "x": x, "y": y, "width": w, "height": h,
        "background_color": fill,
    }
    ops.append(op)


def add_round_rect(slide, x, y, w, h, fill):
    ops.append({
        "op": "add-shape",
        "slide": slide,
        "shape_type": "ROUND_RECTANGLE",
        "x": x, "y": y, "width": w, "height": h,
        "background_color": fill,
    })


def add_tb(slide, text, x, y, w, h, size=11, color=TEXT_DARK, font=FONT_BODY,
           bold=False, italic=False, align="START", valign="TOP", bg=None,
           line_spacing=125):
    op = {
        "op": "add-textbox",
        "slide": slide,
        "text": text,
        "x": x, "y": y, "width": w, "height": h,
        "font_size": size,
        "color": color,
        "font_family": font,
        "bold": bold,
        "italic": italic,
        "alignment": align,
        "content_alignment": valign,
        "line_spacing": line_spacing,
    }
    if bg:
        op["background_color"] = bg
    ops.append(op)


def add_notes(slide, text):
    ops.append({"op": "set-notes", "slide": slide, "text": text})


def light_chrome(slide, num, title, subtitle=None, section_tag=None):
    ops.append({"op": "set-background", "slide": slide, "color": LIGHT_BG})
    add_rect(slide, 0, 0, 720, 4, FLAME)
    if section_tag:
        add_tb(slide, section_tag.upper(), 30, 10, 420, 13, size=7.5, color=FLAME,
               font=FONT_HEAD, bold=True)
        add_tb(slide, title, 30, 21, 660, 26, size=18.5, color=TEXT_DARK,
               font=FONT_HEAD, bold=True)
        if subtitle:
            add_tb(slide, subtitle, 30, 47, 660, 14, size=8.8, color=TEXT_MUTED,
                   font=FONT_BODY, italic=True)
    else:
        add_tb(slide, title, 30, 14, 660, 28, size=19.5, color=TEXT_DARK,
               font=FONT_HEAD, bold=True)
        if subtitle:
            add_tb(slide, subtitle, 30, 42, 660, 15, size=9.0, color=TEXT_MUTED,
                   font=FONT_BODY, italic=True)
    # Alt bilgi
    add_rect(slide, 30, 381, 660, 0.7, BORDER)
    add_tb(slide, "BIL4123 · Moth-Flame Optimization (MFO) — Literatür ve Algoritma Sunumu",
           30, 384, 540, 14, size=7.3, color=TEXT_MUTED, font=FONT_BODY)
    add_tb(slide, f"{num} / {TOTAL_SLIDES}",
           610, 384, 80, 14, size=7.5, color=TEXT_MUTED, font=FONT_HEAD,
           bold=True, align="END")


def dark_chrome(slide, num, title, subtitle=None, section_tag=None):
    ops.append({"op": "set-background", "slide": slide, "color": DARK_BG})
    add_rect(slide, 0, 0, 720, 4, FLAME_BRIGHT)
    if section_tag:
        add_tb(slide, section_tag.upper(), 30, 10, 420, 13, size=7.5, color=GOLD,
               font=FONT_HEAD, bold=True)
        add_tb(slide, title, 30, 21, 660, 26, size=19.0, color=WHITE,
               font=FONT_HEAD, bold=True)
        if subtitle:
            add_tb(slide, subtitle, 30, 47, 660, 14, size=8.8, color=TEXT_LIGHT_MUTED,
                   font=FONT_BODY)
    else:
        add_tb(slide, title, 30, 14, 660, 28, size=19.5, color=WHITE,
               font=FONT_HEAD, bold=True)
    add_rect(slide, 30, 381, 660, 0.7, DARK_BORDER)
    add_tb(slide, "BIL4123 · Moth-Flame Optimization (MFO) — Literatür ve Algoritma Sunumu",
           30, 384, 540, 14, size=7.3, color="#94A3B8", font=FONT_BODY)
    add_tb(slide, f"{num} / {TOTAL_SLIDES}",
           610, 384, 80, 14, size=7.5, color="#94A3B8", font=FONT_HEAD,
           bold=True, align="END")


def card(slide, x, y, w, h, title, body, header_bg=NAVY, header_fg=WHITE,
         body_bg=WHITE, body_fg=TEXT_BODY, title_size=10.5, body_size=8.8,
         accent_top=None, body_ls=126):
    """Baslik + govde kombinasyonlu modern kart."""
    if accent_top:
        add_rect(slide, x, y, w, 3.5, accent_top)
        add_tb(slide, title, x, y + 3.5, w, 24, size=title_size, color=header_fg,
               font=FONT_HEAD, bold=True, valign="MIDDLE", bg=header_bg)
        add_tb(slide, body, x, y + 27.5, w, h - 27.5, size=body_size, color=body_fg,
               font=FONT_BODY, valign="TOP", bg=body_bg, line_spacing=body_ls)
    else:
        add_tb(slide, title, x, y, w, 24, size=title_size, color=header_fg,
               font=FONT_HEAD, bold=True, valign="MIDDLE", bg=header_bg)
        add_tb(slide, body, x, y + 24, w, h - 24, size=body_size, color=body_fg,
               font=FONT_BODY, valign="TOP", bg=body_bg, line_spacing=body_ls)


def set_col_widths(table_id, widths_pt):
    for idx, w in enumerate(widths_pt):
        ops.append({
            "op": "updateTableColumnProperties",
            "updateTableColumnProperties": {
                "objectId": table_id,
                "columnIndices": [idx],
                "tableColumnProperties": {
                    "columnWidth": {"magnitude": w, "unit": "PT"}
                },
                "fields": "columnWidth",
            },
        })


# ==============================================================================
# SLAYT 1: KAPAK (KOYU TEMA)
# ==============================================================================
ops.append({"op": "delete-element", "element": "i0"})
ops.append({"op": "delete-element", "element": "i1"})
ops.append({"op": "set-background", "slide": "p", "color": DARK_BG})

# Dekoratif geometrik vurgular
add_rect("p", 0, 0, 12, 405, FLAME_BRIGHT)
add_rect("p", 660, 0, 60, 405, "#132033")
add_rect("p", 688, 60, 4, 285, FLAME_BRIGHT)
add_rect("p", 62, 68, 56, 4, GOLD)

add_tb("p", "BIL4123  ·  META-SEZGİSEL OPTİMİZASYON PROJESİ",
       62, 82, 540, 20, size=10, color=FLAME_BRIGHT, font=FONT_HEAD, bold=True)

add_tb("p", "Moth-Flame Optimization\n(MFO)",
       62, 108, 570, 96, size=36, color=WHITE, font=FONT_HEAD, bold=True, line_spacing=112)

add_tb("p", "Güve-Alev Optimizasyonu: Biyolojik İlham, Matematiksel Yapı,\nAlgoritma Adımları, Simülasyon ve Literatür Uygulamaları",
       62, 212, 560, 52, size=13.5, color=TEXT_LIGHT_MUTED, font=FONT_BODY, line_spacing=138)

# Alt bilgi karti (duzenlenebilir yer tutucular)
add_tb("p",
       "Hazırlayan:  [Ad Soyad / Grup Üyeleri]        |        "
       "Bölüm / Üniversite:  [Üniversite Adı]\n"
       "Ders Sorumlusu:  [Öğretim Üyesi]        |        Tarih:  2026        |        "
       "Kaynak:  Mirjalili (2015) & Güncel Literatür",
       62, 304, 576, 50, size=9.2, color="#E2E8F0", font=FONT_BODY,
       bg=DARK_CARD, valign="MIDDLE", line_spacing=148)
add_rect("p", 62, 304, 4, 50, GOLD)

add_notes("p",
          "Hoş geldiniz. Bu sunumda BIL4123 dersi kapsamında literatür taramasını yaptığımız "
          "Moth-Flame Optimization (Güve-Alev Optimizasyonu, MFO) algoritmasını adım adım inceleyeceğiz. "
          "Algoritmanın ne olduğunu, doğadaki enine yönelim mantığını, matematiksel formüllerini, "
          "adım adım sözde kodunu, gerçek 2D simülasyon yakınsamasını ve güncel akademik uygulamalarını ele alacağız.")


# ==============================================================================
# SLAYT 2: SUNUM AKISI (KOYU TEMA, 3x2 KART IZGARASI)
# ==============================================================================
ops.append({"op": "add-slide", "layout": "BLANK", "id": "S2"})
dark_chrome("S2", 2, "Sunum Akışı ve İçerik Yol Haritası",
            "Literatür araştırmasına dayalı 6 aşamalı sistematik inceleme", "Yol Haritası")

agenda_items = [
    ("01", "Temel & Biyolojik İlham", "MFO nedir, kurucu çalışma (Mirjalili, 2015) ve enine yönelim mekanizması.", "Slayt 3–5", SKY),
    ("02", "Matematiksel Model", "MFO = (I, P, T), matrisler, logaritmik spiral, adaptif alev azaltma ve elitizm.", "Slayt 6–8", FLAME_BRIGHT),
    ("03", "Algoritma Adımları", "Görsel akış şeması, satır numaralı sözde kod ve zaman karmaşıklığı analizi.", "Slayt 9–10", GOLD),
    ("04", "2D Çalışma Simülasyonu", "Gerçek Python MFO koşturmasıyla 2D Rastrigin üzerinde keşiften sömürüye geçiş.", "Slayt 11", "#34D399"),
    ("05", "Gerçek Dünya Kullanımları", "Enerji, güç, mekanik, kontrol, tıp, görüntü işleme, öznitelik seçimi ve İHA ağları.", "Slayt 12–13", "#A78BFA"),
    ("06", "Analiz & Varyantlar", "PSO/GA/GWO karşılaştırması, zayıf yönler, modern varyantlar ve APA 7 kaynakça.", "Slayt 14–17", "#FB7185"),
]
for idx, (num_txt, head, desc, range_txt, col) in enumerate(agenda_items):
    c = idx % 3
    r = idx // 3
    x = 30 + c * 224
    y = 78 + r * 142
    add_rect("S2", x, y, 212, 126, DARK_CARD)
    add_rect("S2", x, y, 212, 4, col)
    add_tb("S2", num_txt, x + 12, y + 12, 52, 28, size=22, color=col, font=FONT_HEAD, bold=True)
    add_tb("S2", range_txt, x + 132, y + 17, 68, 18, size=8.0, color="#94A3B8",
           font=FONT_HEAD, bold=True, align="END")
    add_tb("S2", head, x + 12, y + 46, 188, 22, size=11.5, color=WHITE, font=FONT_HEAD, bold=True)
    add_tb("S2", desc, x + 12, y + 70, 188, 48, size=8.7, color=TEXT_LIGHT_MUTED,
           font=FONT_BODY, line_spacing=132)

add_notes("S2",
          "Sunumumuz 6 bölümden oluşuyor. Önce algoritmanın biyolojik mantığını ve kavram eşleştirmesini "
          "kuracağız, ardından matematiksel denklemleri ve sözde kodu detaylandıracağız. "
          "Sonrasında Python'da çalıştırdığımız gerçek 2D simülasyonu, literatürden doğrulanmış "
          "uygulama alanlarını ve karşılaştırmalı eleştirel analizi paylaşacağız.")


# ==============================================================================
# SLAYT 3: MFO ALGORITMASI NEDIR? (ACIK TEMA, 3 STAT KARTI + 2 KART)
# ==============================================================================
ops.append({"op": "add-slide", "layout": "BLANK", "id": "S3"})
light_chrome("S3", 3, "MFO Algoritması Nedir?",
             "Doğa esinli, popülasyon tabanlı sürü zekası meta-sezgiseli", "01 · Giriş")

stats = [
    ("2015", "Kuruluş Yılı", "Seyedali Mirjalili\nKnowledge-Based Systems (Cilt 89, 228–249)", NAVY),
    ("4.900+", "Akademik Atıf", "En yüksek atıf alan sürü zekası\nmeta-sezgisellerinden biri (OpenAlex)", FLAME),
    ("29 + 7", "İlk Doğrulama", "29 benchmark fonksiyonu + 7 gerçek\nmühendislik problemi (ör. deniz pervanesi)", BLUE),
]
for i, (big, lbl, sub, col) in enumerate(stats):
    x = 30 + i * 224
    add_rect("S3", x, 72, 212, 102, WHITE)
    add_rect("S3", x, 72, 212, 4, col)
    add_tb("S3", big, x + 14, 84, 184, 38, size=29, color=col, font=FONT_HEAD, bold=True)
    add_tb("S3", lbl, x + 14, 122, 184, 18, size=10.5, color=TEXT_DARK, font=FONT_HEAD, bold=True)
    add_tb("S3", sub, x + 14, 141, 184, 28, size=7.8, color=TEXT_MUTED, font=FONT_BODY, line_spacing=124)

card("S3", 30, 192, 322, 174,
     "Temel Tanım ve Mantık",
     "• Popülasyon tabanlı, türev gerektirmeyen ('kara kutu') optimizasyon algoritmasıdır.\n"
     "• Güveler arama uzayındaki aday çözümleri; alevler ise o ana kadar bulunan en iyi konumları temsil eder.\n"
     "• Matematiksel hedef: Karmaşık, doğrusal olmayan ve kısıtlı uzaylarda küresel optimumu verimli biçimde bulmak.\n"
     "• Gradyan bilgisi gerekmediği için süreksiz veya gürültülü amaç fonksiyonlarında da doğrudan çalışır.",
     header_bg=NAVY, body_bg=WHITE, body_size=9.2, accent_top=BLUE, body_ls=136)

card("S3", 368, 192, 322, 174,
     "Literatürdeki Önemi ve Derlemeler",
     "• İlk karşılaştırmada PSO, GSA, BA, FPA, SMS, FA ve GA algoritmalarına karşı üstün rekabet göstermiştir.\n"
     "• Shehab vd. (2020, Neural Comput. Appl.): İlk 5 yılın tüm modifiye, hibrit ve ikili varyantlarını sınıflandırır.\n"
     "• Sahoo vd. (2023, Arch. Comput. Methods Eng.): Teori, arama iyileştirmeleri ve çok amaçlı uygulamalar.\n"
     "• Zamani, Mirjalili vd. (2024): Kurucu yazarın dahil olduğu güncel eleştirel ve istatistiksel inceleme.",
     header_bg=FLAME, body_bg=FLAME_TINT, body_size=9.2, accent_top=GOLD, body_ls=136)

add_notes("S3",
          "MFO, 2015 yılında Seyedali Mirjalili tarafından Knowledge-Based Systems dergisinde yayımlanan "
          "doğa esinli bir sürü zekası meta-sezgiselidir. Makale yaklaşık 4.939 atıfla alanın en etkili "
          "çalışmalarından biridir. Orijinal makalede 29 standart test fonksiyonu ve deniz pervanesi tasarımı "
          "dahil 7 gerçek mühendislik probleminde test edilmiştir. Sunumda ayrıca Shehab 2020, Sahoo 2023 ve "
          "Mirjalili'nin ortak yazarı olduğu Zamani 2024 eleştirel derlemelerinden yararlandık.")


# ==============================================================================
# SLAYT 4: BIYOLOJIK ILHAM - ENINE YONELIM (FIG01)
# ==============================================================================
ops.append({"op": "add-slide", "layout": "BLANK", "id": "S4"})
light_chrome("S4", 4, "Biyolojik İlham: Enine Yönelim (Transverse Orientation)",
             "Doğadaki navigasyon 'tuzağının' güçlü bir optimizasyon stratejisine dönüşümü", "01 · Biyolojik Temel")

fit_image("S4", "fig01_transverse_orientation.png", 30, 68, 660, 214)

card("S4", 30, 290, 322, 82,
     "Ay (Uzak Işık) → Doğrusal Uçuş",
     "Ay çok uzakta olduğu için ışınlar pratikte paraleldir. Güve ışığa karşı sabit bir α açısı koruyarak uzun mesafeleri düz çizgide kat eder.",
     header_bg=BLUE, body_bg=BLUE_TINT, title_size=9.8, body_size=8.6, body_ls=128)

card("S4", 368, 290, 322, 82,
     "Alev (Yakın Işık) → Logaritmik Spiral",
     "Yapay ışık radyal yayılır; sabit α açısı korumaya çalışan güve içe kıvrılır. Mirjalili (2015) bu spiral yaklaşmayı en iyi çözümleri taramak için modellemiştir.",
     header_bg=FLAME, body_bg=FLAME_TINT, title_size=9.8, body_size=8.6, body_ls=128)

add_notes("S4",
          "MFO'nun biyolojik ilhamı güvelerin gece uçuşunda kullandığı Enine Yönelim (Transverse Orientation) "
          "mekanizmasıdır. Sol panelde Ay çok uzakta olduğundan ışık ışınları paraleldir; güve sabit bir alfa "
          "açısı koruyarak düz uçar. Sağ panelde ise bir mum veya lamba çok yakın olduğundan ışınlar radyal yayılır. "
          "Aynı sabit açıyı korumaya çalışan güve her adımda içe kıvrılır ve alev etrafında logaritmik bir spiral çizer. "
          "Mirjalili bu doğal davranışı en iyi aday çözümlerin (alevlerin) etrafında sistematik arama yapmak için kullanmıştır.")


# ==============================================================================
# SLAYT 5: DOGADAN MATEMATIGE KAVRAM ESLESTIRMESI (NATIVE TABLO)
# ==============================================================================
ops.append({"op": "add-slide", "layout": "BLANK", "id": "S5"})
light_chrome("S5", 5, "Doğadan Matematiğe Kavram Eşleştirmesi",
             "Biyolojik terminolojinin optimizasyon uzayındaki kesin matematiksel karşılıkları", "01 · Terminoloji")

ops.append({"op": "add-table", "slide": "S5", "rows": 9, "cols": 4, "id": "TBL_MAP",
            "x": 30, "y": 68, "width": 660, "height": 262})
set_col_widths("TBL_MAP", [155, 195, 95, 215])

map_rows = [
    ["Doğal Kavram", "Algoritmadaki Karşılığı", "Sembol", "Görevi"],
    ["Güveler (Moths)", "Hareket eden aday çözümler", "M (n × d)", "Problem değişken vektörlerini taşır"],
    ["Alevler (Flames)", "En iyi çözümler (elit bayraklar)", "F (n × d)", "Güvelere rehberlik eder, en iyiyi korur"],
    ["Güve konumu kalitesi", "Güve uygunluk (fitness) değerleri", "OM (n × 1)", "Her aday çözümün başarısını ölçer"],
    ["Alev konumu kalitesi", "Alev uygunluk değerleri", "OF (n × 1)", "Alevlerin iyiden kötüye sıralanmasını sağlar"],
    ["Güve sürüsü büyüklüğü", "Popülasyon boyutu (ajan sayısı)", "n (veya N)", "Paralel arama ajanı sayısı"],
    ["Uçuş ortamı eksenleri", "Karar değişkeni (problem) boyutu", "d", "Optimize edilecek parametre sayısı"],
    ["Spiral sıkılığı", "Logaritmik spiral şekil sabiti", "b (genelde 1)", "Spiral eğrisinin açılma geometrisi"],
    ["Yakınlık & aktif ışıklar", "Konum, yakınsama ve alev sayısı", "t, r, flame_no", "t∈[r,1], r∈[-2,-1], flame_no: N → 1"],
]
for ri, row in enumerate(map_rows):
    for ci, txt in enumerate(row):
        is_hdr = (ri == 0)
        bg = NAVY if is_hdr else (WHITE if ri % 2 == 1 else "#F1F5F9")
        fg = WHITE if is_hdr else (FLAME if ci == 2 else TEXT_DARK)
        ops.append({
            "op": "set-table-cell",
            "table": "TBL_MAP",
            "row": ri, "col": ci,
            "text": txt,
            "bold": is_hdr or ci in (0, 2),
            "font_size": 8.7 if is_hdr else 8.1,
            "color": fg,
            "font_family": FONT_HEAD if is_hdr else FONT_BODY,
            "background_color": bg,
        })

# Alt vurgu bandi
add_rect("S5", 30, 340, 5, 32, FLAME)
add_tb("S5",
       "KRİTİK FARK:  Güveler arama uzayında aktif olarak uçan arama ajanlarıdır; Alevler ise güvelerin o ana kadar "
       "bulduğu en iyi konumlara dikilmiş 'bayraklar'dır. Böylece en iyi çözüm hiçbir iterasyonda kaybolmaz.",
       35, 340, 655, 32, size=8.6, color=TEXT_DARK, font=FONT_BODY, bold=False,
       bg=FLAME_TINT, valign="MIDDLE", line_spacing=124)

add_notes("S5",
          "Bu tabloda doğadaki her kavramın algoritmadaki matematiksel karşılığını görüyoruz. "
          "En kritik nokta güve ile alev arasındaki farktır: Güveler gerçekten hareket eden arama ajanlarıdır; "
          "alevler ise güvelerin şimdiye kadar bulduğu en iyi noktalara dikilmiş bayraklar gibidir. "
          "Her güve bir alevin etrafında spiral çizer ve daha iyi bir konum bulursa alevler güncellenir.")


# ==============================================================================
# SLAYT 6: MATEMATIKSEL CERCEVE MFO = (I, P, T) VE MATRISLER
# ==============================================================================
ops.append({"op": "add-slide", "layout": "BLANK", "id": "S6"})
light_chrome("S6", 6, "Matematiksel Çerçeve: MFO = (I, P, T)",
             "Üçlü fonksiyonel yapı, matris gösterimi ve rastgele başlatma denklemi", "02 · Matematiksel Model")

# Sol: Uclu cerceve kartlari + eq_init
tuples = [
    ("I  —  Başlatma (Initialization)", "Ø → {M, OM}:  Alt/üst sınırlar [lb, ub] içinde rastgele ilk güve popülasyonu ve uygunlukları.", BLUE, BLUE_TINT),
    ("P  —  Ana Döngü (Population Update)", "M → M:  Güveler logaritmik spiral ile güncellenir, alevler elitist biçimde yeniden sıralanır.", FLAME, FLAME_TINT),
    ("T  —  Durma Koşulu (Termination)", "M → {true, false}:  Genellikle l > T_max olduğunda durur ve en iyi alev F₁ döndürülür.", GREEN, GREEN_TINT),
]
for i, (t_head, t_desc, col, bg) in enumerate(tuples):
    y = 70 + i * 62
    add_rect("S6", 30, y, 4.5, 52, col)
    add_tb("S6", t_head, 34.5, y, 315, 20, size=9.6, color=col, font=FONT_HEAD, bold=True, bg=bg, valign="MIDDLE")
    add_tb("S6", t_desc, 34.5, y + 20, 315, 32, size=8.4, color=TEXT_BODY, font=FONT_BODY, bg=bg, valign="TOP", line_spacing=124)

# Sol alt: Baslatma denklemi kutusu
add_rect("S6", 30, 268, 320, 100, WHITE)
add_rect("S6", 30, 268, 320, 3, BLUE)
add_tb("S6", "Rastgele Başlatma Denklemi (I)", 40, 275, 300, 16, size=9.2, color=NAVY, font=FONT_HEAD, bold=True)
fit_image("S6", "eq_init.png", 38, 294, 304, 62)

# Sag: Matrisler kutusu
add_rect("S6", 368, 70, 322, 298, WHITE)
add_rect("S6", 368, 70, 322, 3.5, FLAME)
add_tb("S6", "Güve (M) ve Alev (F) Matris Gösterimi", 380, 80, 298, 20, size=10.5, color=TEXT_DARK, font=FONT_HEAD, bold=True)
fit_image("S6", "eq_matrices.png", 378, 104, 302, 146)
add_rect("S6", 382, 260, 294, 0.8, BORDER)
add_tb("S6",
       "• M (n × d): n adet güve ve her birinin d boyutlu karar değişkeni vektörü.\n"
       "• OM (n × 1): Her güve için hesaplanan amaç fonksiyonu (uygunluk) değeri.\n"
       "• F (n × d) ve OF (n × 1): En iyi n çözümün sırasıyla tutulduğu alev matrisi ve uygunluk vektörü.\n"
       "• lb_j, ub_j: j. karar değişkeninin alt ve üst arama sınırları.",
       382, 268, 294, 92, size=8.3, color=TEXT_BODY, font=FONT_BODY, line_spacing=130)

add_notes("S6",
          "Mirjalili (2015) MFO algoritmasını üçlü bir fonksiyonel çerçeve olarak tanımlar: I başlatma, "
          "P popülasyon güncelleme ve T durma koşulu. Başlangıçta n güve ve d karar değişkeni için "
          "lb ile ub sınırları arasında düzgün rastgele bir M matrisi oluşturulur ve uygunluklar OM vektörüne "
          "yazılır. Aynı boyuttaki F matrisi ise en iyi çözümleri sıralı biçimde saklar.")


# ==============================================================================
# SLAYT 7: CEKIRDEK MATEMATIK - LOGARITMIK SPIRAL (FIG02)
# ==============================================================================
ops.append({"op": "add-slide", "layout": "BLANK", "id": "S7"})
light_chrome("S7", 7, "Çekirdek Matematik: Logaritmik Spiral Denklemi",
             "Her güve, atandığı alev etrafında logaritmik spiral yörünge izleyerek konumunu günceller", "02 · Çekirdek Denklem")

# Sol ust: Ana denklem
add_rect("S7", 30, 68, 326, 98, WHITE)
add_rect("S7", 30, 68, 326, 4, FLAME)
add_tb("S7", "Spiral Konum Güncelleme Fonksiyonu", 40, 76, 306, 16, size=9.2, color=FLAME, font=FONT_HEAD, bold=True)
fit_image("S7", "eq_spiral.png", 36, 94, 314, 64)

# Sol alt: 3 kosul ve cos(2*pi*t) avantaji
card("S7", 30, 178, 326, 114,
     "Mirjalili'nin 3 Spiral Tasarım Koşulu",
     "1. Başlangıç noktası: Spiralin ilk noktası güvenin mevcut konumu (Mᵢ) olmalıdır.\n"
     "2. Bitiş noktası: Spiralin hedef/merkez noktası atandığı alev (F_j) olmalıdır.\n"
     "3. Sınır kontrolü: Spiral salınım genliği arama uzayının sınırlarını aşmamalıdır.",
     header_bg=NAVY, body_bg=WHITE, title_size=9.5, body_size=8.6, accent_top=BLUE, body_ls=134)

add_rect("S7", 30, 302, 5, 68, AMBER)
add_tb("S7",
       "Neden cos(2πt) Terimi Kritik?\n"
       "• t = −1 iken güve aleve en yakın; t = +1 iken alevden en uzak konumdadır.\n"
       "• cos(2πt) işaret değiştirdiği için güve yalnızca kendisi ile alev arasında kalmaz, "
       "alevin öbür tarafını (360° çevreyi) de tarar.",
       35, 302, 321, 68, size=8.4, color=TEXT_DARK, font=FONT_BODY, bg="#FFFBEB",
       valign="MIDDLE", line_spacing=128)

# Sag: fig02
add_rect("S7", 368, 68, 322, 302, WHITE)
add_rect("S7", 368, 68, 322, 3, BLUE)
fit_image("S7", "fig02_logarithmic_spiral.png", 374, 78, 310, 282)

add_notes("S7",
          "MFO'nun kalbi logaritmik spiral güncelleme denklemidir: S(M_i, F_j) = D_i * e^(b*t) * cos(2*pi*t) + F_j. "
          "Burada D_i, güve ile alev arasındaki boyut bazlı mutlak mesafedir. b genellikle 1 alınan spiral "
          "şekil sabitidir. t ise [r, 1] aralığında rastgele seçilir. Sağdaki grafikte mavi gölgeli bölgelere "
          "dikkat edin: cos(2*pi*t) negatif olduğunda güve alevin öbür tarafına geçebilir; bu özellik yerel "
          "aramayı ve çevre keşfini aynı denklemde birleştirir.")


# ==============================================================================
# SLAYT 8: KESIF -> SOMURU DENGESI & ELITIZM (FIG03)
# ==============================================================================
ops.append({"op": "add-slide", "layout": "BLANK", "id": "S8"})
light_chrome("S8", 8, "Keşif → Sömürü Dengesi ve Elitizm",
             "Adaptif alev azaltma, yakınsama sabiti r ve 2N → N elitist güncelleme", "02 · Denge ve Elitizm")

# Ust: fig03
add_rect("S8", 30, 66, 660, 198, WHITE)
fit_image("S8", "fig03_adaptive_flame_and_r.png", 36, 70, 648, 190)

# Alt sol: Denklemler & atama kurali
add_rect("S8", 30, 274, 342, 98, WHITE)
add_rect("S8", 30, 274, 342, 3.5, FLAME)
fit_image("S8", "eq_flame_r.png", 38, 282, 326, 68)
add_tb("S8", "Atama:  i ≤ flame_no → Fᵢ   |   i > flame_no → F_flame_no",
       38, 350, 326, 16, size=8.0, color=NAVY, font=FONT_HEAD, bold=True, align="CENTER")

# Alt sag: Elitizm
card("S8", 386, 274, 304, 98,
     "Yerleşik Elitizm (2N → N Stratejisi)",
     "• l = 1'de güveler sıralanır ve ilk alevler (F) olur.\n"
     "• Sonraki her iterasyonda güncel güveler (Mₜ) ile önceki alevler (Fₜ₋₁) birleştirilir (toplam 2N çözüm).\n"
     "• Uygunluğa göre sıralanıp en iyi N çözüm yeni Fₜ olur → en iyi çözüm asla kaybedilmez.",
     header_bg=GREEN, body_bg=GREEN_TINT, title_size=9.5, body_size=8.2, body_ls=126)

add_notes("S8",
          "Tüm güveler sonuna kadar N farklı alevin etrafında dönerse sömürü gücü zayıflar. "
          "Bu nedenle MFO'da aktif alev sayısı (flame_no) iterasyon boyunca doğrusal olarak N'den 1'e indirilir. "
          "İlk iterasyonlarda yüksek keşif, son iterasyonlarda ise en iyi alev F1 etrafında yoğun sömürü yapılır. "
          "Aynı zamanda yakınsama sabiti r, -1'den -2'ye inerek t'nin aleve yakın bölgeleri daha sık seçmesini sağlar. "
          "Sağ alttaki 2N→N elitist sıralama mekanizması ise en iyi çözümün hiçbir zaman kaybolmamasını garanti eder.")


# ==============================================================================
# SLAYT 9: ALGORITMA ADIMLARI (1/2) - AKIS SEMASI (FIG04)
# ==============================================================================
ops.append({"op": "add-slide", "layout": "BLANK", "id": "S9"})
light_chrome("S9", 9, "Matematiksel Algoritma Adımları (1/2): Akış Şeması",
             "Başlatmadan durma koşuluna uçtan uca MFO yürütme akışı", "03 · Algoritma")

add_rect("S9", 30, 66, 660, 248, WHITE)
add_rect("S9", 30, 66, 660, 3, NAVY)
fit_image("S9", "fig04_mfo_flowchart.png", 38, 72, 644, 236)

steps_strip = [
    ("1", "Başlatma (I)", "N × d boyutunda\nrastgele M üret", BLUE),
    ("2", "Değerlendir & Sırala", "Sınır kontrolü, OM,\n2N → N elitist F", GREEN),
    ("3", "Spiral Güncelle (P)", "flame_no & r güncelle,\nS(M_i, F_j) uygula", FLAME),
    ("4", "Durma (T) & Çıktı", "l > T_max ise dur,\nF₁ ve OF₁ döndür", NAVY),
]
for i, (snum, shead, sdesc, col) in enumerate(steps_strip):
    x = 30 + i * 168
    add_rect("S9", x, 323, 156, 48, WHITE)
    add_rect("S9", x, 323, 24, 48, col)
    add_tb("S9", snum, x, 323, 24, 48, size=13, color=WHITE, font=FONT_HEAD, bold=True, align="CENTER", valign="MIDDLE")
    add_tb("S9", shead, x + 30, 328, 120, 16, size=8.4, color=col, font=FONT_HEAD, bold=True)
    add_tb("S9", sdesc, x + 30, 344, 120, 24, size=7.4, color=TEXT_BODY, font=FONT_BODY, line_spacing=116)

add_notes("S9",
          "Bu akış şemasında MFO'nun tek bir iterasyonda neler yaptığını net biçimde görebiliriz. "
          "Başlangıçta rastgele N güve oluşturulur. Her iterasyonda sınır kontrolü ve uygunluk hesabı yapılır; "
          "l=1 ise doğrudan sıralanıp F olur, sonraki iterasyonlarda önceki alevlerle birleştirilerek 2N çözümden "
          "en iyi N'i seçilir. Ardından flame_no ve r güncellenip indeks kontrolüyle her güve kendi alevi "
          "veya son aktif alev etrafında logaritmik spiral ile yeni konumuna taşınır.")


# ==============================================================================
# SLAYT 10: ALGORITMA ADIMLARI (2/2) - SOZDE KOD & KARMASIKLIK
# ==============================================================================
ops.append({"op": "add-slide", "layout": "BLANK", "id": "S10"})
light_chrome("S10", 10, "Matematiksel Algoritma Adımları (2/2): Sözde Kod & Karmaşıklık",
             "Standart MFO pseudocode ve hesaplama maliyeti analizi (Mirjalili, 2015)", "03 · Sözde Kod")

# Sol: Koyu kod blogu
add_rect("S10", 30, 68, 396, 302, DARK_BG)
add_rect("S10", 30, 68, 396, 22, DARK_CARD)
add_tb("S10", "● ● ●   MFO_Algoritmasi.pseudo", 40, 69, 300, 20, size=8.0, color=GOLD, font=FONT_MONO, bold=True, valign="MIDDLE")

pseudocode = (
    "01  Başla: M matrisini [lb, ub] içinde rastgele başlat; l = 1\n"
    "02  While (l <= T_max) do\n"
    "03      flame_no = round(N - l * (N - 1) / T_max)\n"
    "04      Her güve M_i için: sınır kontrolü ve OM_i = f(M_i)\n"
    "05      If l == 1 then\n"
    "06          F = sort(M);  OF = sort(OM)\n"
    "07      Else\n"
    "08          Birleştir (F_{t-1} ∪ M_t) → sırala → en iyi N'i F, OF al\n"
    "09      r = -1 + l * (-1 / T_max)\n"
    "10      For i = 1 to N do\n"
    "11          For j = 1 to d do\n"
    "12              t = (r - 1) * rand() + 1\n"
    "13              k = i  if i <= flame_no  else  flame_no\n"
    "14              D = |F(k, j) - M(i, j)|\n"
    "15              M(i, j) = D * exp(b*t) * cos(2*pi*t) + F(k, j)\n"
    "16      l = l + 1\n"
    "17  Return En iyi alev F_1 ve uygunluk değeri OF_1"
)
add_tb("S10", pseudocode, 38, 96, 380, 266, size=7.85, color="#E2E8F0",
       font=FONT_MONO, line_spacing=140)

# Sag ust: Karmasiklik denklem karti
add_rect("S10", 440, 68, 250, 108, WHITE)
add_rect("S10", 440, 68, 250, 4, FLAME)
add_tb("S10", "Zaman Karmaşıklığı (T İterasyon)", 450, 77, 230, 18, size=9.8, color=TEXT_DARK, font=FONT_HEAD, bold=True)
fit_image("S10", "eq_complexity.png", 446, 98, 238, 66)

# Sag alt: Bilesen dagilimi + Pratik cikarim
card("S10", 440, 186, 250, 114,
     "Maliyet Bileşenleri",
     "• Sıralama (2N / N):  Quicksort en kötü O(n²); MergeSort / ortalama O(n log n).\n"
     "• Spiral güncelleme:  n güve × d boyut = O(nd).\n"
     "• Amaç fonksiyonu:  Her iterasyonda n değerlendirme (genelde gerçek darboğaz).",
     header_bg=NAVY, body_bg=WHITE, title_size=9.5, body_size=8.2, accent_top=BLUE, body_ls=126)

add_rect("S10", 440, 310, 4.5, 60, GREEN)
add_tb("S10",
       "Pratik Tasarım Notu:  Karmaşıklık boyut d ile doğrusal, popülasyon n ile karesel (en kötü) büyür. "
       "Literatürde genellikle n = 20–50 tercih edilir.",
       444.5, 310, 245.5, 60, size=8.1, color=TEXT_DARK, font=FONT_BODY, bg=GREEN_TINT,
       valign="MIDDLE", line_spacing=126)

add_notes("S10",
          "Sol tarafta standart MFO'nun 17 satırlık temiz sözde kodu yer alıyor. Dikkat ederseniz 13. satır "
          "aktif alev indeksini tek satırda özetler. Zaman karmaşıklığı açısından her iterasyonda sıralama "
          "ve n*d boyutlu konum güncellemesi yapılır. Quicksort kullanıldığında en kötü durum O(T(n² + nd)), "
          "ortalama durumda veya MergeSort ile O(T(n log n + nd)) olur. Bu yüzden literatürde popülasyon "
          "boyutu genellikle 20 ile 50 arasında tutulur.")


# ==============================================================================
# SLAYT 11: GERCEK 2D MFO SIMULASYONU (KOYU VURGU SLAYTI, FIG05)
# ==============================================================================
ops.append({"op": "add-slide", "layout": "BLANK", "id": "S11"})
dark_chrome("S11", 11, "Örnek Simülasyon: 2D Çok Modlu Uzayda MFO",
            "Gerçek Python MFO koşturması — 2D Rastrigin (çok sayıda yerel optimum, global min = 0.0)",
            "04 · Canlı Simülasyon")

# Parametre rozetleri
params = [
    ("Fonksiyon", "2D Rastrigin"),
    ("Popülasyon (N)", "30 güve"),
    ("İterasyon (T_max)", "150"),
    ("Spiral Sabiti (b)", "1.0"),
    ("Başlangıç OF₁", f"{SIM['iter_1_best']:.3f}"),
    ("Nihai OF₁", f"{SIM['iter_150_best']:.3f} ✓"),
]
for i, (pl, pv) in enumerate(params):
    x = 30 + i * 111
    add_rect("S11", x, 68, 105, 36, DARK_CARD)
    add_rect("S11", x, 68, 105, 2.5, "#34D399" if i == 5 else FLAME_BRIGHT)
    add_tb("S11", pl, x + 6, 72, 93, 12, size=6.9, color="#94A3B8", font=FONT_BODY)
    add_tb("S11", pv, x + 6, 84, 93, 17, size=9.2, color="#34D399" if i == 5 else WHITE, font=FONT_HEAD, bold=True)

# Ana 4 panelli gorsel
fit_image("S11", "fig05_mfo_2d_simulation.png", 26, 114, 668, 198)

# Alt 3 evre aciklamasi
phases = [
    ("İterasyon 1 — Keşif", f"flame_no = 30 | OF₁ = {SIM['iter_1_best']:.3f}\nGüveler tüm arama uzayına dağılmış; her güve farklı alevle yerel çukurları paralel tarar.", SKY),
    ("İterasyon 40 — Odaklanma", f"flame_no = 22 | OF₁ = {SIM['iter_40_best']:.3f}\nDaha kötü alevler elenmiş, güveler (0,0) çevresindeki umut vadeden bölgeye toplanıyor.", GOLD),
    ("İterasyon 150 — Sömürü", f"flame_no = 1 | OF₁ = {SIM['iter_150_best']:.3f}\nTüm sürü tek en iyi alevde (0,0) birleşerek tam küresel minimuma yakınsamıştır.", "#34D399"),
]
for i, (ph_t, ph_b, col) in enumerate(phases):
    x = 30 + i * 224
    add_rect("S11", x, 318, 4, 54, col)
    add_tb("S11", ph_t, x + 10, 320, 200, 15, size=8.9, color=col, font=FONT_HEAD, bold=True)
    add_tb("S11", ph_b, x + 10, 336, 200, 34, size=7.8, color=TEXT_LIGHT_MUTED, font=FONT_BODY, line_spacing=122)

add_notes("S11",
          "Bu slayt teoriyi somut bir Python simülasyonuyla kanıtlıyor. Çok sayıda yerel çukur barındıran "
          "zorlu 2D Rastrigin fonksiyonu üzerinde N=30 güve, T_max=150 iterasyon ve b=1 ile standart MFO'yu "
          f"çalıştırdık (seed=42). Başlangıçta en iyi uygunluk OF1 = {SIM['iter_1_best']:.3f} iken, "
          f"40. iterasyonda {SIM['iter_40_best']:.3f} değerine düşmüş ve 150. iterasyonda tam küresel minimum "
          f"olan {SIM['iter_150_best']:.3f} değerine ulaşmıştır. Log ölçekli yakınsama eğrisi 80. iterasyon "
          "civarında hassas sömürüye geçildiğini göstermektedir.")


# ==============================================================================
# SLAYT 12: NERELERDE & NICIN KULLANILIR (1/2) - ENERJI, MEKANIK, KONTROL
# ==============================================================================
ops.append({"op": "add-slide", "layout": "BLANK", "id": "S12"})
light_chrome("S12", 12, "Nerelerde ve Niçin Kullanılır? (1/2): Mühendislik & Enerji",
             "Niçin MFO? Doğrusal olmayan, türevlenemeyen, çok kısıtlı mühendislik uzaylarında kararlı yakınsama",
             "05 · Uygulama Alanları")

apps_1 = [
    ("1. Yenilenebilir Enerji (Güneş Hücresi)",
     "Allam, Yousri & Eteiba (2016) · Energy Convers. Manag. (Elsevier)",
     "• Problem: Çok kristalli 3-diyotlu PV modelinin doğrusal olmayan 9 fiziksel parametresini kestirmek.\n"
     "• Neden MFO? Analitik çözüm zor; türevsiz sürekli arama gerekir.\n"
     "• Sonuç: FPA ve DE/BBO'ya göre daha düşük RMSE ve daha kararlı yakınsama.",
     FLAME, FLAME_TINT),
    ("2. Güç Sistemleri (Optimal Power Flow)",
     "Buch, Trivedi & Jangir (2017) · Cogent Engineering",
     "• Problem: IEEE 30-bara ve 57-bara şebekelerde yakıt maliyeti, kayıp ve voltaj sapmasını minimize etmek.\n"
     "• Neden MFO? Eşzamanlı eşitsizlik/eşitlik kısıtları altında dengeli arama.\n"
     "• Sonuç: Wilcoxon & Friedman testleriyle doğrulanan üstün rekabetçilik.",
     "#B45309", "#FFFBEB"),
    ("3. Mekanik & Yapısal Tasarım",
     "Mirjalili (2015) & Khalilpourazari (2019, WCMFO) · Soft Computing",
     "• Problem: Deniz pervanesi itme verimi; kaynaklı kiriş, basınçlı kap, çekme/basma yayı, kafes ve dişli kutusu maliyeti.\n"
     "• Neden MFO? Ceza fonksiyonlu karmaşık kısıtlı tasarım uzayı.\n"
     "• Sonuç: Hibrit WCMFO standart WCA ve MFO'yu belirgin şekilde geride bıraktı.",
     NAVY, "#F1F5F9"),
    ("4. Kontrol Mühendisliği (Fuzzy-PID)",
     "Dhyani, Panda & Jha (2018) · IJST-TEE (Springer)",
     "• Problem: Doğal olarak kararsız Aktif Manyetik Rulman (AMB) sisteminde Fuzzy-PID kazançlarını ayarlamak.\n"
     "• Neden MFO? Aşım (overshoot), yerleşme süresi ve ITAE eşzamanlı minimizasyonu.\n"
     "• Sonuç: Klasik PID ve diğer yöntemlere göre daha hızlı kararlılık.",
     BLUE, BLUE_TINT),
]
for idx, (head, cite, body, col, bg) in enumerate(apps_1):
    c = idx % 2
    r = idx // 2
    x = 30 + c * 336
    y = 72 + r * 150
    add_rect("S12", x, y, 324, 138, bg)
    add_rect("S12", x, y, 324, 28, col)
    add_tb("S12", head, x + 10, y + 3, 304, 22, size=10.0, color=WHITE, font=FONT_HEAD, bold=True, valign="MIDDLE")
    add_tb("S12", cite, x + 10, y + 33, 304, 15, size=7.6, color=col, font=FONT_BODY, italic=True, bold=True)
    add_tb("S12", body, x + 10, y + 50, 304, 82, size=8.3, color=TEXT_DARK, font=FONT_BODY, line_spacing=128)

add_notes("S12",
          "Mühendislikte MFO'nun tercih edilmesinin temel nedeni, türev alınamayan ve çok sayıda kısıt içeren "
          "doğrusal olmayan modellerde ek parametre yükü olmadan çalışabilmesidir. Enerji alanında Allam vd. (2016) "
          "3-diyotlu güneş hücresi modelinde çok düşük RMSE elde etmiş; Buch vd. (2017) IEEE 30/57-bara OPF "
          "problemini çözmüştür. Mekanik tasarımda deniz pervanesinden basınçlı kaba kadar birçok problemde ve "
          "kontrol alanında kararsız aktif manyetik rulman Fuzzy-PID ayarında başarılı sonuçlar alınmıştır.")


# ==============================================================================
# SLAYT 13: NERELERDE & NICIN KULLANILIR (2/2) - YZ, TIP, GORUNTU, AGLAR (PDF VERILERI)
# ==============================================================================
ops.append({"op": "add-slide", "layout": "BLANK", "id": "S13"})
light_chrome("S13", 13, "Nerelerde ve Niçin Kullanılır? (2/2): YZ, Tıp, Görüntü & Ağlar",
             "Doğrulanmış 4 tam metin makale PDF'inden somut nicel bulgularla uygulama panoraması",
             "05 · Uygulama Alanları & PDF Bulguları")

pdf_cards = [
    ("Görüntü Bölütleme & Cilt Lezyonu (Aziz 2017; Khan 2021)",
     "• Aziz vd. (2017, ESWA): Otsu çok seviyeli eşiklemede yüksek PSNR/SSIM.\n"
     "• Khan vd. (2021, Diagnostics PDF): IMFO derin öznitelik seçimiyle HAM10000'de "
     "%90,67 doğruluk (orijinal MFO %86,24 → +4,43 puan); PH2 segmentasyon %98,70.",
     GREEN, GREEN_TINT),
    ("İkili MFO & Medikal Öznitelik Seçimi (Nadimi-Shahraki & Mirjalili 2021)",
     "• 7 medikal veri setinde 12 B-MFO varyantı (S, V ve yeni U-şekilli transfer).\n"
     "• Friedman 1. sıra (5.20) > BPSO (6.76) > BSSA (10.0) > bGWO (14.9) > BDA (17.2).\n"
     "• Leukemia (U2): %99,98 doğruluk, 7129 → 669 öznitelik (%90,6 azalma).",
     "#6D28D9", "#F5F3FF"),
    ("Yazılım Hata Tahmini (Tumar vd. 2020 — IEEE Access PDF)",
     "• EBMFO (S/V + EPD + ADASYN 0.8) ile 15 PROMISE projesinde öznitelik seçimi.\n"
     "• EBMFOV3: 10/15 (%67) projede en iyi AUC (rank 1.8) ve 13/15 (%87) projede en az öznitelik (rank 1.17).",
     FLAME, FLAME_TINT),
    ("Tıbbi KELM & WSN / FANET İHA Ağları (Wang 2017; Bharany 2022)",
     "• Wang vd. (2017, Neurocomputing): Kaotik MFO + KELM ile meme kanseri/Parkinson teşhisi.\n"
     "• Bharany vd. (2022, Sustainability PDF): EECP-MFO (İHA kümeleme) 5 metrikte PSO/ACO/GWO'yu geçti; "
     "küme başı (CH) kararlılığı 3≤k≤12 (vs. ACO 4–19, GWO 2–18).",
     "#0F766E", "#F0FDFA"),
]
for idx, (hd, bd, col, bg) in enumerate(pdf_cards):
    y = 68 + idx * 76
    add_rect("S13", 30, y, 4.5, 68, col)
    add_tb("S13", hd, 34.5, y, 362, 18, size=8.6, color=col, font=FONT_HEAD, bold=True, bg=bg, valign="MIDDLE")
    add_tb("S13", bd, 34.5, y + 18, 362, 50, size=7.75, color=TEXT_DARK, font=FONT_BODY, bg=bg, line_spacing=122)

# Sag: fig06 radyal harita
add_rect("S13", 408, 68, 282, 296, WHITE)
add_rect("S13", 408, 68, 282, 3, FLAME)
fit_image("S13", "fig06_application_map.png", 412, 78, 274, 240)
add_tb("S13", "8 ana uygulama alanı ve\nliteratürdeki temsilci çalışmalar",
       414, 324, 270, 32, size=8.0, color=TEXT_MUTED, font=FONT_BODY, italic=True, align="CENTER")

add_notes("S13",
          "Projemizde tam metin PDF'lerini incelediğimiz 4 güncel çalışma MFO'nun yapay zeka ve ağlardaki gücünü "
          "somut sayılarla ortaya koyuyor: Khan vd. (2021) cilt lezyonu sınıflandırmada IMFO ile HAM10000'de "
          "%90,67 doğruluğa ulaşıp orijinal MFO'yu 4,43 puan geçmiştir. Mirjalili'nin ortak yazarı olduğu "
          "B-MFO (2021) çalışması Leukemia veri setinde öznitelik sayısını %90,6 azaltarak %99,98 doğruluğa "
          "ulaşmış ve Friedman testinde 1. olmuştur. Tumar vd. (2020) yazılım hata tahmininde EBMFOV3 ile "
          "projelerin %87'sinde en az öznitelikle yüksek AUC elde etmiştir. Bharany vd. (2022) ise FANET İHA "
          "ağlarında enerji-etkin kümelemede PSO, ACO ve GWO protokollerini 5 metriğin tamamında geçmiştir.")


# ==============================================================================
# SLAYT 14: KARSILASTIRMALI ANALIZ - MFO vs PSO, GA, GWO
# ==============================================================================
ops.append({"op": "add-slide", "layout": "BLANK", "id": "S14"})
light_chrome("S14", 14, "Karşılaştırmalı Analiz: MFO vs. PSO, GA ve GWO",
             "BIL4123 kapsamındaki klasik meta-sezgisellerle kavramsal ve yapısal farklar",
             "06 · Karşılaştırma")

ops.append({"op": "add-table", "slide": "S14", "rows": 7, "cols": 5, "id": "TBL_CMP",
            "x": 30, "y": 68, "width": 660, "height": 218})
set_col_widths("TBL_CMP", [112, 158, 134, 128, 128])

cmp_rows = [
    ["Özellik", "MFO (Güve-Alev)", "PSO (Parçacık)", "GA (Genetik)", "GWO (Gri Kurt)"],
    ["Doğal İlham", "Işığa enine yönelim (spiral)", "Kuş / balık sürü hareketi", "Doğal seçilim & evrim", "Hiyerarşik avlanma"],
    ["Rehber Sayısı", "N farklı alev → 1'e iner", "Tek gbest + pbest", "Seçilen ebeveynler", "Sabit 3 lider (α, β, δ)"],
    ["Hareket Yapısı", "Logaritmik spiral + cos(2πt)", "Hız + konum vektörü", "Çaprazlama & mutasyon", "Lider çevresi daraltma"],
    ["Keşif → Sömürü", "flame_no azaltma & r: -1→-2", "Atalet ağırlığı (w)", "Mutasyon/seçilim baskısı", "a katsayısı (2 → 0)"],
    ["Elitizm", "Yerleşik (2N → N sıralama)", "pbest / gbest hafızası", "İsteğe bağlı kopyalama", "α, β, δ liderleri"],
    ["Parametre Yükü", "Çok az (N, T, b = 1)", "w, c₁, c₂ ayarı kritik", "Çaprazlama, mutasyon vb.", "Çok az (N, T)"],
]
for ri, row in enumerate(cmp_rows):
    for ci, txt in enumerate(row):
        is_hdr = (ri == 0)
        is_mfo = (ci == 1)
        if is_hdr:
            bg = FLAME if is_mfo else NAVY
            fg = WHITE
        elif is_mfo:
            bg = "#FFF7ED"
            fg = TEXT_DARK
        else:
            bg = WHITE if ri % 2 == 1 else "#F1F5F9"
            fg = TEXT_DARK
        ops.append({
            "op": "set-table-cell",
            "table": "TBL_CMP",
            "row": ri, "col": ci,
            "text": txt,
            "bold": is_hdr or ci == 0 or is_mfo,
            "font_size": 8.6 if is_hdr else 7.9,
            "color": fg,
            "font_family": FONT_HEAD if is_hdr else FONT_BODY,
            "background_color": bg,
        })

# Alt 2 ozgun tasarim farki karti
card("S14", 30, 298, 322, 74,
     "Özgün Tasarım 1: Çoklu Alev Ataması",
     "PSO'da tüm sürü tek bir gbest noktasına çekildiği için yerel optimuma kilitlenme riski yüksektir. MFO başlangıçta her güveye farklı bir alev atayarak arama uzayının farklı çukurlarını paralel araştırır.",
     header_bg=FLAME, body_bg=FLAME_TINT, title_size=9.3, body_size=8.1, body_ls=124)

card("S14", 368, 298, 322, 74,
     "Özgün Tasarım 2: 360° Spiral Salınımı",
     "cos(2πt) teriminin işaret değiştirmesi sayesinde güveler yalnızca alev ile kendileri arasındaki çizgide sıkışmaz; alevin öbür tarafını da tarayarak yerel sömürü kalitesini artırır.",
     header_bg=BLUE, body_bg=BLUE_TINT, title_size=9.3, body_size=8.1, body_ls=124)

add_notes("S14",
          "MFO'yu ders kapsamında işlenen PSO, GA ve GWO ile karşılaştırdığımızda iki özgün tasarım kararı "
          "öne çıkıyor: Birincisi çoklu alev ataması; başlangıçta her güve kendi farklı alevini takip ettiği için "
          "PSO'daki erken gbest kilitlenmesi azaltılır. İkincisi logaritmik spiraldeki cos(2*pi*t) teriminin "
          "alevin öbür tarafına geçişe izin vermesidir. Parametre sayısının çok az olması da mühendislik "
          "uygulamalarında önemli bir kullanım kolaylığı sağlar.")


# ==============================================================================
# SLAYT 15: GUCLU / ZAYIF YONLER & VARYANTLAR
# ==============================================================================
ops.append({"op": "add-slide", "layout": "BLANK", "id": "S15"})
light_chrome("S15", 15, "Güçlü / Zayıf Yönler ve Geliştirilmiş Varyantlar",
             "Zamani, Nadimi-Shahraki & Mirjalili (2024) ve Sahoo vd. (2023) eleştirel bulguları",
             "06 · Eleştirel Değerlendirme")

# Sol ust: Guclu yonler
card("S15", 30, 68, 296, 138,
     "✓  Güçlü Yönler",
     "• Basit & türevsiz ('kara kutu') yapı; kolay kodlanır.\n"
     "• Çok az kontrol parametresi (N, T, b = 1).\n"
     "• Yerleşik elitizm (F matrisi en iyi N çözümü korur).\n"
     "• Düşük/orta boyutlu çok modlu ve kısıtlı mühendislik problemlerinde güçlü yakınsama.",
     header_bg=GREEN, body_bg=GREEN_TINT, title_size=9.8, body_size=8.5, body_ls=134)

# Sol alt: Zayif yonler
card("S15", 30, 218, 296, 154,
     "⚠  Bilinen Zayıf Yönler",
     "• Yüksek boyutta erken yakınsama ve çeşitlilik kaybı (flame_no hızla düşebilir).\n"
     "• Bireyler arası doğrudan iletişim yoktur; yalnızca sıralı alevler üzerinden dolaylı etkileşim.\n"
     "• Sabit lineer r ve flame_no azalması her problem topolojisine uygun olmayabilir.\n"
     "• Doğal olarak sürekli uzay içindir; ayrık/çok amaçlı yapılar ek mekanizma gerektirir.",
     header_bg=RED, body_bg=RED_TINT, title_size=9.8, body_size=8.2, body_ls=128)

# Sag: 6 Varyant Karti
add_tb("S15", "Zayıf Yönleri Gideren Yüksek Atıflı MFO Varyantları",
       342, 66, 348, 20, size=10.0, color=NAVY, font=FONT_HEAD, bold=True)

variants = [
    ("LMFO", "Li vd. (2016) · Lévy Uçuşu", "Ağır kuyruklu nadir uzun sıçramalarla yerel optimum çukurlarından kaçış sağlar.", BLUE),
    ("EMFO", "Xu vd. (2019) · Mutasyon Stratejisi", "Gauss, Cauchy ve Lévy mutasyonlarıyla küresel keşif / yerel arama dengesi kurar.", NAVY),
    ("IMFO", "Pelusi vd. (2020) · Hibrit Faz", "Keşif ile sömürü arasına uyarlanabilir 'hibrit arama fazı' ekleyerek çeşitliliği korur.", FLAME),
    ("NS-MFO", "Savsani & Tawhid (2017) · Çok Amaçlı", "Baskın olmayan sıralama & kalabalık mesafesiyle Pareto tabanlı çok amaçlı çözüm.", "#6D28D9"),
    ("CMFO", "Wang vd. (2017) · Kaotik Haritalar", "Rastgele sayılar yerine kaotik haritalarla erken iterasyon çeşitliliğini artırır.", "#0F766E"),
    ("B-MFO / EBMFO", "Tumar (2020); Mirjalili (2021) · İkili", "S, V ve U-şekilli transfer fonksiyonları (+ EPD / ADASYN) ile öznitelik seçimi.", "#B45309"),
]
for i, (code, ref, desc, col) in enumerate(variants):
    y = 90 + i * 47.5
    add_rect("S15", 342, y, 348, 41, WHITE)
    add_rect("S15", 342, y, 86, 41, col)
    add_tb("S15", code, 344, y, 82, 41, size=8.4, color=WHITE, font=FONT_HEAD, bold=True, align="CENTER", valign="MIDDLE")
    add_tb("S15", ref, 434, y + 3, 250, 14, size=7.8, color=col, font=FONT_HEAD, bold=True)
    add_tb("S15", desc, 434, y + 17, 250, 22, size=7.5, color=TEXT_BODY, font=FONT_BODY, line_spacing=116)

add_notes("S15",
          "Mirjalili'nin bizzat ortak yazarı olduğu 2024 eleştirel derlemesine göre standart MFO'nun en önemli "
          "zayıf yönü yüksek boyutlu problemlerde erken yakınsamadır. Ayrıca doğrusal flame_no ve r azalması her "
          "problemde ideal olmayabilir. Sağ tarafta bu eksiklikleri doğrudan çözen 6 yüksek atıflı varyantı "
          "görüyorsunuz: yerel optimumdan kaçmak için Lévy uçuşlu LMFO, çeşitlilik için mutasyonlu EMFO, "
          "çok amaçlı problemler için NS-MFO ve ikili öznitelik seçimi için B-MFO/EBMFO.")


# ==============================================================================
# SLAYT 16: OZET VE SONUC (KOYU KAPANIS SLAYTI)
# ==============================================================================
ops.append({"op": "add-slide", "layout": "BLANK", "id": "S16"})
dark_chrome("S16", 16, "Özet ve Sonuç",
            "Literatür incelemesinden temel çıkarımlar ve gelecek yönelimler", "Kapanış")

conclusions = [
    ("01", "Zarif Doğal Matematik",
     "Güvelerin enine yönelim tuzağını, logaritmik spiral (S), adaptif alev azaltma (flame_no) ve 2N → N elitist sıralama ile birleştiren sade ama güçlü bir paradigma.",
     SKY),
    ("02", "Ne Zaman MFO Seçilmeli?",
     "Türev alınamayan, doğrusal olmayan, kısıtlı mühendislik, enerji, görüntü işleme ve ML problemlerinde. Yüksek boyut veya ayrık uzaylarda LMFO, EMFO ya da B-MFO önerilir.",
     FLAME_BRIGHT),
    ("03", "Gelecek Yönelimler",
     "Doğrusal olmayan / öz-uyarlamalı flame_no eğrileri, derin öğrenme hiperparametre optimizasyonu ve bir sonraki adım olarak etkileşimli MFO animasyonu (03_Demo_Animasyon).",
     "#34D399"),
]
for i, (num_t, hd, bd, col) in enumerate(conclusions):
    x = 30 + i * 224
    add_rect("S16", x, 80, 212, 198, DARK_CARD)
    add_rect("S16", x, 80, 212, 5, col)
    add_tb("S16", num_t, x + 16, 98, 60, 32, size=24, color=col, font=FONT_HEAD, bold=True)
    add_tb("S16", hd, x + 16, 138, 180, 28, size=12.0, color=WHITE, font=FONT_HEAD, bold=True, line_spacing=116)
    add_tb("S16", bd, x + 16, 174, 180, 92, size=9.0, color=TEXT_LIGHT_MUTED, font=FONT_BODY, line_spacing=136)

# Alt kapanis bandi
add_rect("S16", 30, 300, 660, 62, DARK_CARD_ALT)
add_rect("S16", 30, 300, 660, 3, GOLD)
add_tb("S16", "Teşekkür Ederiz — Sorularınız ve Katkılarınız?",
       30, 308, 660, 28, size=17.5, color=WHITE, font=FONT_HEAD, bold=True, align="CENTER", valign="MIDDLE")
add_tb("S16", "Sonraki Slayt: Doğrulanmış APA 7 Kaynakça Listesi (21 Akademik Kaynak)",
       30, 338, 660, 18, size=8.6, color=GOLD, font=FONT_BODY, align="CENTER")

add_notes("S16",
          "Özetle MFO, doğadaki basit bir navigasyon ilkesini temiz bir logaritmik spiral ve adaptif elitist "
          "mekanizmaya çeviren güçlü bir meta-sezgiseldir. Uygulayıcı olarak problemimiz türevsiz ve sürekli "
          "ise standart MFO güçlü bir başlangıç noktasıdır; ikili veya çok yüksek boyutlu problemlerde ise "
          "B-MFO, EBMFO, LMFO veya EMFO gibi literatürde doğrulanmış varyantlar tercih edilmelidir. Dinlediğiniz için teşekkürler.")


# ==============================================================================
# SLAYT 17: KAYNAKCA (APA 7, 2 SUTUN, 21 DOGRULANMIS KAYNAK)
# ==============================================================================
ops.append({"op": "add-slide", "layout": "BLANK", "id": "S17"})
light_chrome("S17", 17, "Kaynakça (APA 7)",
             "Doğrulanmış kurucu makale, derlemeler, varyantlar ve gerçek dünya uygulamaları", "Referanslar")

refs_left = (
    "A. Kurucu Makale ve Temel Derlemeler\n"
    "• Mirjalili, S. (2015). Moth-flame optimization algorithm: A novel nature-inspired heuristic paradigm. Knowledge-Based Systems, 89, 228–249.\n"
    "• Shehab, M., Abualigah, L., Al Hamad, H. A., Alabool, H., Alshinwan, M., & Khasawneh, A. M. (2020). Moth–flame optimization algorithm: variants and applications. Neural Computing and Applications, 32(14), 9859–9884.\n"
    "• Sahoo, S. K., Saha, A. K., Ezugwu, A. E., vd. (2023). Moth Flame Optimization: Theory, Modifications, Hybridizations, and Applications. Arch. Comput. Methods Eng., 30, 391–426.\n"
    "• Zamani, H., Nadimi-Shahraki, M. H., Mirjalili, S., Soleimanian Gharehchopogh, F., & Oliva, D. (2024). A Critical Review of Moth-Flame Optimization Algorithm and Its Variants. Arch. Comput. Methods Eng.\n\n"
    "B. Matematiksel Geliştirmeler ve Varyantlar\n"
    "• Li, Z., Zhou, Y., Zhang, S., & Song, J. (2016). Lévy-flight moth-flame algorithm for function optimization. Math. Probl. Eng., 2016, 1423930.\n"
    "• Savsani, V., & Tawhid, M. A. (2017). Non-dominated sorting moth flame optimization (NS-MFO). Eng. Appl. Artif. Intell., 63, 20–32.\n"
    "• Khalilpourazari, S., & Khalilpourazary, S. (2019). Hybrid WCA and MFO algorithm. Soft Computing, 23(5), 1699–1722.\n"
    "• Xu, Y., Chen, H., Luo, J., vd. (2019). Enhanced Moth-flame optimizer with mutation strategy. Information Sciences, 492, 181–203.\n"
    "• Pelusi, D., Mascella, R., Tallini, L., vd. (2020). Improved MFO with hybrid search phase. Knowledge-Based Systems, 191, 105277."
)

refs_right = (
    "C. Gerçek Dünya Uygulama Makaleleri\n"
    "• Allam, D., Yousri, D. A., & Eteiba, M. B. (2016). Parameters extraction of the three diode model for solar cell using MFO. Energy Convers. Manag., 123, 535–548.\n"
    "• Zawbaa, H. M., Emary, E., Pârv, B., & Sharawi, M. (2016). Feature Selection Approach based on MFO. IEEE CEC, 4612–4617.\n"
    "• Aziz, M. A. E., Ewees, A. A., & Hassanien, A. E. (2017). WOA and MFO for multilevel thresholding image segmentation. Expert Syst. Appl., 83, 242–256.\n"
    "• Buch, H., Trivedi, I. N., & Jangir, P. (2017). MFO to solve optimal power flow. Cogent Engineering, 4(1), 1286731.\n"
    "• Wang, M., Chen, H., Yang, B., vd. (2017). Chaotic MFO for optimal KELM in medical diagnoses. Neurocomputing, 267, 69–84.\n"
    "• Dhyani, A., Panda, M. K., & Jha, B. (2018). MFO-Based Fuzzy-PID Controller for Active Magnetic Bearing. IJST-TEE, 42, 451–463.\n"
    "• Mittal, N. (2019). MFO Energy Efficient Clustered Routing for WSN. Wireless Pers. Commun., 104, 677–694.\n"
    "• Kotary, D. K., & Nanda, S. J. (2020). Diffusion MFO clustering in WSN. Eng. Appl. Artif. Intell., 87, 103342.\n\n"
    "D. Korpustaki Tam Metin PDF Makaleler\n"
    "• Tumar, I., Hassouneh, Y., Turabieh, H., & Thaher, T. (2020). Enhanced Binary MFO for Software Fault Prediction. IEEE Access, 8, 8041–8055.\n"
    "• Khan, M. A., Sharif, M., Akram, T., Damaševičius, R., & Maskeliūnas, R. (2021). Skin lesion segmentation using deep learning and IMFO. Diagnostics, 11(5), 811.\n"
    "• Nadimi-Shahraki, M. H., Banaie-Dezfouli, M., Zamani, H., Taghian, S., & Mirjalili, S. (2021). B-MFO for Feature Selection. Computers, 10(11), 136.\n"
    "• Bharany, S., Sharma, S., Bhatia, S., vd. (2022). Energy Efficient Clustering Protocol for FANETS Using MFO. Sustainability, 14(10), 6159."
)

add_rect("S17", 30, 66, 324, 306, WHITE)
add_rect("S17", 30, 66, 324, 3, NAVY)
add_tb("S17", refs_left, 38, 74, 308, 290, size=6.6, color=TEXT_BODY, font=FONT_BODY, line_spacing=122)

add_rect("S17", 366, 66, 324, 306, WHITE)
add_rect("S17", 366, 66, 324, 3, FLAME)
add_tb("S17", refs_right, 374, 74, 308, 290, size=6.4, color=TEXT_BODY, font=FONT_BODY, line_spacing=120)

add_notes("S17",
          "Bu slaytta sunum boyunca atıf yapılan tüm doğrulanmış kaynaklar APA 7 formatında listelenmiştir. "
          "Dört ana bölümde toplam 21 akademik yayın yer almaktadır; tüm DOI bağlantıları ve BibTeX bloğu "
          "projenin 01_Literatur/04_kaynakca_apa_bibtex_ve_arama_rehberi.md dosyasında mevcuttur.")


# ==============================================================================
# CIKTI DOSYALARINI KAYDET
# ==============================================================================
batch_path = BASE_DIR / "gslides_batch.json"
img_plan_path = BASE_DIR / "gslides_images.json"

batch_path.write_text(json.dumps(ops, indent=2, ensure_ascii=False), encoding="utf-8")
img_plan_path.write_text(json.dumps(img_plan, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"Batch JSON yazildi: {batch_path} ({len(ops)} operasyon)")
print(f"Gorsel plani yazildi: {img_plan_path} ({len(img_plan)} gorsel)")
