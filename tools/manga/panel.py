"""コマ割りの道具（第3話 作り直しから）。
1080x1350 のページに、四角・斜めのコマを置き、AIの絵を切り取って入れる。吹き出し・ナレーションも描く。
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import re
SANS = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
SERIF = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
BLACK = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
INK = (34, 30, 28); NAVY = (52, 70, 107); ORANGE = (232, 140, 70); CREAM = (251, 246, 236); GREEN = (15, 58, 42)
W, H = 1080, 1350

def F(sz, f=SANS):
    return ImageFont.truetype(f, sz, index=0)

def kana(c):
    return re.match(r'[぀-ヿ、。！？…ー「」『』（）]', c) is not None

def page(bg='white'):
    return Image.new('RGB', (W, H), bg)

def fill_poly(pg, poly, src, focus=(0.5, 0.5), zoom=1.0, flip=False, border=5):
    """poly（点のリスト）の中に src を cover で入れる。focus は src の中で見せたい中心（0〜1）、zoom>1 で寄る"""
    if isinstance(src, str):
        src = Image.open(src).convert('RGB')
    if flip:
        src = src.transpose(Image.FLIP_LEFT_RIGHT)
    xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
    x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
    bw, bh = x1 - x0, y1 - y0
    s = max(bw / src.width, bh / src.height) * zoom
    im = src.resize((max(1, round(src.width * s)), max(1, round(src.height * s))), Image.LANCZOS)
    cx = focus[0] * im.width; cy = focus[1] * im.height
    left = min(max(0, cx - bw / 2), im.width - bw); top = min(max(0, cy - bh / 2), im.height - bh)
    crop = im.crop((round(left), round(top), round(left) + bw, round(top) + bh))
    mask = Image.new('L', (W, H), 0); ImageDraw.Draw(mask).polygon(poly, fill=255)
    layer = Image.new('RGB', (W, H)); layer.paste(crop, (x0, y0))
    pg.paste(layer, (0, 0), mask)
    if border:
        ImageDraw.Draw(pg).line(poly + [poly[0]], fill=INK, width=border, joint='curve')
    L, T = round(left), round(top)
    return lambda sx, sy: (x0 + sx * s - L, y0 + sy * s - T)

def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

def flat(pg, poly, color, border=5):
    d = ImageDraw.Draw(pg); d.polygon(poly, fill=color)
    if border:
        d.line(poly + [poly[0]], fill=INK, width=border, joint='curve')

def _lines_w(lines, size):
    return max(sum(F(size, SERIF if kana(c) else SANS).getlength(c) for c in l) for l in lines)

def text(pg, center, t, size, color=INK, lh=1.38, align='c'):
    d = ImageDraw.Draw(pg); lines = t.split('\n'); x, y = center
    y0 = y - size * lh * (len(lines) - 1) / 2
    for i, l in enumerate(lines):
        ws = [F(size, SERIF if kana(c) else SANS).getlength(c) for c in l]
        xx = x - sum(ws) / 2 if align == 'c' else x
        for c, w in zip(l, ws):
            d.text((xx, y0 + i * size * lh), c, font=F(size, SERIF if kana(c) else SANS), fill=color, anchor='lm'); xx += w

def bubble(pg, center, t, size=34, tail=None, pad=(34, 26), shape='oval', fill='white', color=INK, w=4):
    """吹き出し。center=(x,y)、tail=(x,y) しっぽの先。文字量に合わせて大きさが決まる"""
    lines = t.split('\n'); tw = _lines_w(lines, size); th = size * 1.38 * len(lines)
    rx = tw / 2 + pad[0]; ry = th / 2 + pad[1]
    if shape == 'oval':
        rx *= 1.16; ry *= 1.22
    x, y = center; box = (x - rx, y - ry, x + rx, y + ry)
    d = ImageDraw.Draw(pg)
    if tail:
        tx, ty = tail; import math
        ang = math.atan2(ty - y, tx - x); bx = x + math.cos(ang) * rx * 0.7; by = y + math.sin(ang) * ry * 0.7
        px, py = -math.sin(ang) * 20, math.cos(ang) * 20
        tri = [(bx + px, by + py), (tx, ty), (bx - px, by - py)]
        d.polygon(tri, fill=fill, outline=color); d.line(tri, fill=color, width=w)
    if shape == 'oval':
        d.ellipse(box, fill=fill, outline=color, width=w)
    elif shape == 'think':
        d.rounded_rectangle(box, radius=int(ry), fill=fill, outline=color, width=w)
    else:
        d.rounded_rectangle(box, radius=26, fill=fill, outline=color, width=w)
    if tail:
        d.polygon([tri[0], ((tri[0][0] + tri[2][0]) / 2 + (x - (tri[0][0] + tri[2][0]) / 2) * .3, (tri[0][1] + tri[2][1]) / 2 + (y - (tri[0][1] + tri[2][1]) / 2) * .3), tri[2]], fill=fill)
    text(pg, (x, y + size * 0.05), t, size, color)
    return box

def narr(pg, xy, t, size=30, fill='white', color=INK, w=4, pad=(22, 14)):
    lines = t.split('\n'); tw = _lines_w(lines, size); th = size * 1.38 * len(lines)
    x, y = xy; box = (x, y, x + tw + pad[0] * 2, y + th + pad[1] * 2)
    d = ImageDraw.Draw(pg); d.rectangle(box, fill=fill, outline=INK, width=w)
    text(pg, ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2 + size * 0.05), t, size, color)
    return box

def sfx(pg, xy, t, size=64, color=ORANGE, stroke=8, angle=0):
    tile = Image.new('RGBA', (size * (len(t) + 2), size * 2), (0, 0, 0, 0))
    ImageDraw.Draw(tile).text((tile.width / 2, tile.height / 2), t, font=F(size, BLACK), fill=color, stroke_width=stroke, stroke_fill='white', anchor='mm')
    if angle:
        tile = tile.rotate(angle, expand=True, resample=Image.BICUBIC)
    pg.paste(tile, (int(xy[0] - tile.width / 2), int(xy[1] - tile.height / 2)), tile)

def tag(pg, t, xy=(48, 40), color=NAVY, size=26):
    d = ImageDraw.Draw(pg); f = F(size); w = f.getlength(t) + 40; x, y = xy
    d.rounded_rectangle((x, y, x + w, y + size + 22), radius=(size + 22) // 2, fill=color)
    d.text((x + 20, y + (size + 22) / 2), t, font=f, fill='white', anchor='lm')
