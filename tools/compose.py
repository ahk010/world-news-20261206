#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont, ImageOps
import os, sys, hashlib

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
ASSETS = os.path.join(ROOT, 'assets', 'panels')
OUT = os.path.join(ROOT, 'entry.png')

BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
REG = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'

W, H = 1024, 1024
BG = (11,31,58)

def wrap(text, font, max_width, max_lines):
    words = text.split()
    lines = []
    cur = ''
    for w in words:
        test = (cur + ' ' + w).strip()
        if ImageDraw.Draw(Image.new('RGB',(1,1))).textlength(test, font=font) <= max_width:
            cur = test
        else:
            if cur == '':
                s = ''
                for ch in w:
                    if ImageDraw.Draw(Image.new('RGB',(1,1))).textlength(s+ch, font=font) <= max_width:
                        s += ch
                    else:
                        break
                lines.append(s)
                cur = ''
            else:
                lines.append(cur)
                cur = w
        if len(lines) == max_lines:
            break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    if len(lines) > 0 and (len(lines) == max_lines) and (' '.join(words) != ' '.join(lines)):
        last = lines[-1]
        ell = '...'
        d = ImageDraw.Draw(Image.new('RGB',(1,1)))
        while d.textlength(last + ell, font=font) > max_width and last:
            last = last[:-1]
        lines[-1] = last + ell if last else ell
    return lines

def cover_resize(im, target_w, target_h):
    iw, ih = im.size
    scale = max(target_w/iw, target_h/ih)
    nw, nh = int(iw*scale+0.5), int(ih*scale+0.5)
    im2 = im.resize((nw, nh), Image.LANCZOS)
    left = (nw - target_w)//2
    top = (nh - target_h)//2
    return im2.crop((left, top, left+target_w, top+target_h))

def draw_top(draw):
    orange = (255,140,0)
    white = (255,255,255)
    grey = (160,160,160)
    f_o = ImageFont.truetype(BOLD, 10)
    f_white = ImageFont.truetype(BOLD, 44)
    f_sub = ImageFont.truetype(REG, 12)
    draw.text(((W)/2 - draw.textlength('THE WORLD IN ONE PICTURE · SUNDAY', font=f_o)/2, 20),
              'THE WORLD IN ONE PICTURE · SUNDAY', fill=orange, font=f_o)
    draw.text(((W)/2 - draw.textlength('6 DECEMBER 2026', font=f_white)/2, 40),
              '6 DECEMBER 2026', fill=white, font=f_white)
    draw.text(((W)/2 - draw.textlength("30 dated stories from every region · every source checked 6 Dec", font=f_sub)/2, 100),
              '30 dated stories from every region · every source checked 6 Dec', fill=grey, font=f_sub)

def main():
    img = Image.new('RGB', (W,H), BG)
    draw = ImageDraw.Draw(img)
    draw_top(draw)

    photos = [
        ('MIDDLE EAST','Five tankers burn in Hormuz','hormuz-f16.jpg'),
        ('EUROPE','Russia strikes Kyiv overnight','kyiv-poland.jpg'),
        ('AFRICA','Gambia votes for president','gambia-vote-v2.jpg'),
        ('MARKETS','Bitcoin crashes to $41,000','btc-crash.jpg'),
        ('TECHNOLOGY','Nvidia delays quarterly report','icon-chip.jpg'),
        ('UNITED STATES','Nidal Hasan executed by firing squad','icon-gavel.jpg'),
    ]
    start_x = 16
    start_y = 150
    thumb_w = 250
    thumb_h = 170
    gap = 8

    f_region = ImageFont.truetype(BOLD, 8)
    f_title = ImageFont.truetype(BOLD, 11)

    orange = (255,140,0)
    white = (255,255,255)

    for idx, (region, title, fname) in enumerate(photos):
        col = idx % 3
        row = idx // 3
        x = start_x + col*(thumb_w + gap)
        y = start_y + row*(thumb_h + gap)
        path = os.path.join(ASSETS, fname)
        try:
            im = Image.open(path).convert('RGB')
        except Exception:
            im = Image.new('RGB', (thumb_w, thumb_h), (100,100,100))
        imc = cover_resize(im, thumb_w, thumb_h)
        img.paste(imc, (x,y))
        bar_h = 50
        bar = Image.new('RGBA', (thumb_w, bar_h), (0,0,0,200))
        img.paste(bar, (x, y+thumb_h-bar_h), bar)
        rx = x+6
        ry = y+thumb_h-bar_h+6
        draw.text((rx, ry), region, font=f_region, fill=orange)
        lines = wrap(title, f_title, thumb_w-12, 2)
        ty = ry + 12
        for li in lines:
            draw.text((rx, ty), li, font=f_title, fill=white)
            ty += int(f_title.size * 1.2)

    last_y_photos = start_y + 2*(thumb_h+gap) - gap

    header_y = 520
    f_h1 = ImageFont.truetype(BOLD, 14)
    f_h1r = ImageFont.truetype(REG, 8)
    draw.text((16, header_y), 'THE DAY IN 30 HEADLINES', font=f_h1, fill=orange)
    txt_r = 'all dated 5-6 Dec 2026 · grouped by region'
    draw.text((W-16 - draw.textlength(txt_r, font=f_h1r), header_y+4), txt_r, font=f_h1r, fill=(160,160,160))

    col_w = (W-32)/3
    col_x = [16 + int(i*col_w) for i in range(3)]
    y0 = 550
    line_h = 26
    f_region_h = ImageFont.truetype(BOLD, 8)
    f_head = ImageFont.truetype(REG, 9)

    headlines = [
        "US Nidal Hasan executed by firing squad at Fort Hood",
        "US John Bolton sentenced to six months over classified files",
        "US Payrolls fall 6,000 in November; unemployment 4%",
        "US Trump posthumously pardons Billie Holiday",
        "US ICE shoots man in San Antonio; he is critical",
        "EUROPE Russian strikes kill 12 across Ukraine, key dam hit",
        "EUROPE Five killed in accident at Russia's Sarov nuclear centre",
        "EUROPE MI6 chief puts Russian casualties at 1.6 million",
        "EUROPE Two men die in Channel crossing; third death in two days",
        "EUROPE UK and France slam Russia's fake Burnham-Macron call",
        "MIDDLE EAST Five tankers ablaze in Strait of Hormuz, IRGC says",
        "MIDDLE EAST US F-16 crashes near Hormuz; pilot rescued by drone boat",
        "MIDDLE EAST Saudi coalition strikes Sanaa in Houthi response",
        "MIDDLE EAST Houthi missile intercepted over Riyadh; drone downed",
        "MIDDLE EAST Eisenkot races to form Israeli government by midnight",
        "MIDDLE EAST Iran's Araghchi says US war goals have failed",
        "ASIA Militants kill eight, take hostages at Pakistan's Reko Diq",
        "ASIA Tunnel fire in eastern China kills 26",
        "ASIA US admiral: China's space weapon test 'brazen'",
        "ASIA China uses water cannon on Philippine vessel",
        "ASIA New Zealand Labour wins second recount",
        "AFRICA Gambia awaits election results as Barrow seeks third term",
        "AFRICA Armed men kill at least 30 in Nigeria's Plateau State",
        "AFRICA RSF drone strikes civilian sites in Sudan's Blue Nile",
        "AFRICA Botswana's 1,098-carat diamond set for world tour",
        "AMERICAS Trump: 'We now run Venezuela' after Maduro's arrest",
        "AMERICAS Stones thrown at Machado's convoy in western Venezuela",
        "AMERICAS Bolsonaro discharged from Brasilia hospital",
        "MARKETS Bitcoin falls 13.8% to $41,399 as crypto rout deepens",
        "MARKETS Nvidia delays 10-Q, flags material weaknesses",
    ]

    overflow = False
    for ci in range(3):
        for ri in range(10):
            idx = ci*10 + ri
            s = headlines[idx]
            parts = s.split(' ',1)
            region = parts[0]
            title = parts[1] if len(parts)>1 else ''
            x = col_x[ci]
            y = int(y0 + ri*line_h)
            draw.text((x, y), region, font=f_region_h, fill=orange)
            rx = x + draw.textlength(region, font=f_region_h) + 6
            maxw = int(col_w - (rx - x) - 6)
            t = title
            d = ImageDraw.Draw(Image.new('RGB',(1,1)))
            while d.textlength(t, font=f_head) > maxw and t:
                t = t[:-1]
            if t != title:
                if len(t) > 3:
                    t = t[:-3] + '...'
                else:
                    t = '...'
            draw.text((rx, y+3), t, font=f_head, fill=white)
            if y+line_h > H-150:
                overflow = True

    last_y_headlines = y0 + 10*line_h

    # BY THE NUMBERS at y=830, height 52
    by_y = 830
    bar_h = 52
    bar = Image.new('RGBA', (W-32, bar_h), (6,20,40,255))
    img.paste(bar, (16, by_y))
    f_by = ImageFont.truetype(BOLD, 12)
    f_small = ImageFont.truetype(REG, 9)
    draw.text((24, by_y+10), 'BY THE NUMBERS', font=f_by, fill=orange)
    items = '5 tankers ablaze in Hormuz · 13 killed at Fort Hood in 2009 · 1.1M Gambian voters registered · $1.5T Pentagon budget request · $41K Bitcoin after 13.8% fall'
    draw.text((24 + draw.textlength('BY THE NUMBERS', font=f_by) + 12, by_y+18), items, font=f_small, fill=(180,180,180))

    # ALSO TODAY strip at y=895 height 34
    also_y = 895
    also_h = 34
    also_bar = Image.new('RGBA', (W, also_h), (6,20,40,255))
    img.paste(also_bar, (0, also_y), also_bar)
    f_also_label = ImageFont.truetype(BOLD, 10)
    f_also_right = ImageFont.truetype(REG, 8)
    draw.text((16, also_y+8), 'ALSO TODAY', font=f_also_label, fill=orange)
    right_text = 'Hasan execution cleared · RSF strikes Blue Nile · China water cannon · NZ Labour recount · Bolsonaro discharged · Sarov nuclear accident · Channel deaths · Botswana diamond tour'
    # left-align right text starting ~20px after ALSO TODAY label
    start_x = 16 + draw.textlength('ALSO TODAY', font=f_also_label) + 20
    avail = W - start_x - 16
    # truncate without wrapping
    rt = right_text
    d = ImageDraw.Draw(Image.new('RGB',(1,1)))
    while d.textlength(rt, font=f_also_right) > avail and rt:
        rt = rt[:-1]
    if rt != right_text:
        if len(rt) > 3:
            rt = rt[:-3] + '...'
        else:
            rt = '...'
    draw.text((start_x, also_y+10), rt, font=f_also_right, fill=(180,180,180))

    # Footer three lines at y=955,970,985
    f_footer = ImageFont.truetype(REG, 8)
    footer1 = 'DATE CHECK — every story dated 5-6 Dec 2026 · UTC day boundaries respected'
    footer2 = 'SOURCES: Reuters · AP · BBC · Al Jazeera · The Guardian · CNN · WSJ'
    footer3 = 'Original editorial layout · all images AI illustrations · compiled 6 Dec 2026'
    for i, t in enumerate([footer1, footer2, footer3]):
        w = draw.textlength(t, font=f_footer)
        draw.text(((W-w)/2, 955 + i*15), t, font=f_footer, fill=(160,160,160))

    # compute and print per-block last y coordinates for self-check
    photos_last_y = last_y_photos
    headlines_last_y = last_y_headlines
    numbers_last_y = by_y + bar_h
    also_last_y = also_y + also_h
    footer_last_y = 985 + 15
    print('photos_last_y:', photos_last_y)
    print('headlines_last_y:', headlines_last_y)
    print('numbers_last_y:', numbers_last_y)
    print('also_last_y:', also_last_y)
    print('footer_last_y:', footer_last_y)
    last_y = max(photos_last_y, headlines_last_y, numbers_last_y, also_last_y, footer_last_y)
    if last_y > H:
        print('Warning: layout exceeds image height:', last_y)
    else:
        print('Layout last y coordinate:', last_y)

    pal = img.convert('P', palette=Image.ADAPTIVE, colors=256)
    final = pal.convert('RGBA')
    final.save(OUT, format='PNG', optimize=True)

    st = os.stat(OUT)
    print('Wrote', OUT, 'size', st.st_size, 'bytes')
    def sha():
        h = hashlib.sha256()
        with open(OUT,'rb') as f:
            h.update(f.read())
        return h.hexdigest()
    s1 = sha(); s2 = sha()
    print('sha256:', s1)
    print('sha256 repeat:', s2)
    print('sha match:', s1==s2)

if __name__=='__main__':
    main()
