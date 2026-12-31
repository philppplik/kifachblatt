#!/usr/bin/env python3
"""Titelbilder fuer den Schwerpunkt KI 2027 im Stil der bestehenden Schwerpunkt-Cover.
Eigene Grafik der Redaktion, kein KI-Bild. Braucht Pillow:
    python3 tools/make_trends_2027_covers.py
Schreibt assets/guides/<slug>.jpg (1600x900, JPEG, unter 350 KB).
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 900
BG = (16, 15, 13)
WHITE = (250, 248, 244)
GREY = (154, 148, 140)
RULE = (58, 55, 50)
GOLD = (250, 191, 73)
VIOLET = (151, 64, 205)
CORAL = (250, 73, 76)
BLUE = (48, 103, 255)
SERIF = '/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf'
SANS = '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'
SANS_R = '/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf'
OUT = 'assets/guides'

COVERS = [
    ('ki-trends-2027', 'Was sich 2027 wirklich ändert', GOLD),
    ('ki-investitionen-2027', '40,3 Milliarden Euro: was die KI-Zahl misst', CORAL),
    ('ki-agenten-2027', 'KI-Agenten 2027: was produktiv wird', VIOLET),
    ('ki-governance-2027', 'KI-Governance 2027: Regeln für Agenten', BLUE),
    ('ki-budget-2027', 'KI-Budget 2027: die fünf Kostenblöcke', GOLD),
    ('ki-richtlinie-vorlage', 'KI-Richtlinie: was wirklich hineingehört', VIOLET),
    ('small-language-models-2027', 'Kleine Modelle: wann sie reichen', CORAL),
    ('open-weight-modelle-2027', 'Offene Modelle: Lücke klein, Fragen offen', BLUE),
    ('ki-rechenzentren-2027', 'KI-Rechenzentren: Strom, Flächen, Grenzen', GOLD),
    ('ki-arbeitsmarkt-2027', 'KI und Arbeitsmarkt: was Studien zeigen', CORAL),
    ('ki-im-handwerk-2027', 'KI im Handwerk: vier Prozent sind der Anfang', GOLD),
    ('ki-kleinunternehmen-2027', 'KI für kleine Betriebe: was wirklich geht', VIOLET),
    ('ki-foerderung-2027', 'KI-Förderung: was offen ist und was endet', BLUE),
    ('ki-datenqualitaet-2027', 'Datenqualität: die Engstelle vor dem Agenten', CORAL),
    ('ki-souveraenitaet-2027', 'Souveräne KI: Abhängigkeit und Ausstieg', GOLD),
]


def tracked(d, xy, text, font, fill, spacing=3):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + spacing
    return x


def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def cover(slug, headline, accent):
    img = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(img)
    f_brand = ImageFont.truetype(SANS, 26)
    f_head = ImageFont.truetype(SERIF, 76)
    f_small = ImageFont.truetype(SANS_R, 22)
    tracked(d, (106, 104), 'KI FACHBLATT', f_brand, WHITE, 2.6)
    tracked(d, (106, 148), 'KI 2027', f_brand, GOLD, 2.6)
    size = 76
    while size > 46:
        f_head = ImageFont.truetype(SERIF, size)
        lines = wrap(d, headline, f_head, 1010)
        if len(lines) <= 3:
            break
        size -= 3
    lh = int(size * 1.16)
    y = 236
    for line in lines:
        d.text((106, y), line, font=f_head, fill=WHITE)
        y += lh
    for i, col in enumerate((VIOLET, GOLD, CORAL)):
        x = 1360 + i * 26
        d.rectangle([x, 232, x + 15, 566], fill=col)
    d.rectangle([106, 690, 1110, 691], fill=RULE)
    d.text((106, 706), 'kifachblatt.de', font=f_small, fill=GREY)
    d.text((106, 742), 'Schwerpunkt KI 2027', font=f_small, fill=GREY)
    d.rectangle([0, 892, W, H], fill=accent)
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, slug + '.jpg')
    q = 92
    while q > 60:
        img.save(path, 'JPEG', quality=q, optimize=True, progressive=True)
        if os.path.getsize(path) <= 340 * 1024:
            break
        q -= 4
    print('%-24s %6.1f KB q=%d' % (slug, os.path.getsize(path) / 1024, q))


if __name__ == '__main__':
    for slug, headline, accent in COVERS:
        cover(slug, headline, accent)
