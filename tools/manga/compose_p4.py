"""インスタ漫画 第4話「AIが言った『最初の一歩』は、稼ぎ方じゃなかった」（12/9）
型：claude/インスタ漫画_コマ割りと情報量.md（四角いコマ・左上→右下・大小差・反応・引き）
Museの条件（12/9 01:24）：具体例を実話にしない／質問文は大きく／文字は左右90px以上内側／投稿文とハッシュタグ必須
"""
import sys, random
from PIL import Image, ImageDraw, ImageFilter
from panel import *
from panel import _lines_w
A = 'art/'
OUT = 'out4/'
M = 36; G = 18; SAFE = 90
which = sys.argv[1:] or [str(i) for i in range(1, 11)]
RED = (178, 74, 60)

def ap(n):
    return Image.open(A + n + '.png').convert('RGB')


import numpy as np
# 人物の範囲（元絵の中の割合）：頭 (x0, y0, x1, y1)、体 (x0, x1)（頭の下〜絵の下まで）
PEOPLE = {  # 人物がいる四角（元絵の割合 x0, y0, x1, y1）。吹き出しはここにかけない
    'A': [(.33, .30, .63, .58), (.08, .50, .80, 1)],
    'B': [(.0, .55, 1, 1)],
    'C': [(.27, .14, .43, .42), (.22, .38, .52, 1), (.62, .12, .81, .38), (.56, .32, .92, 1)],
    'D': [(.30, .25, .82, .62), (.18, .55, .92, 1)],
    'E': [(.28, .05, .49, .33), (.10, .28, .58, 1), (.59, .08, .81, .38), (.54, .32, .90, 1)],
    'F': [(.26, .08, .49, .40), (.10, .35, .56, 1), (.55, .10, .77, .42), (.50, .38, .86, 1)],
    'H': [(.22, .12, .82, .65), (.12, .55, .92, 1)],
    'n1': [(.58, .05, .87, .50), (.48, .45, 1, 1)],
    'n2': [(.10, .07, .38, .50), (.38, .18, .58, .66), (0, .45, .58, 1)],
    'm1': [(.21, .40, .32, .54), (.19, .50, .35, .95), (.33, .37, .45, .53), (.31, .48, .48, .95)],
    'm2': [(.05, .12, .40, .55), (0, .48, .43, 1)],
    'm3': [(.58, .08, .88, .52), (.42, .38, .62, .82), (.42, .48, 1, 1)],
    'm4': [(.64, .12, .97, .58), (.54, .48, .66, .80), (.55, .55, 1, 1)],
    'k1': [(.58, .05, .88, .50), (.60, .45, .80, .72), (.52, .45, 1, 1)],
    'k2': [(.08, .13, .43, .58), (.04, .52, .47, 1)],
    'k3': [(.62, .13, .96, .60), (.55, .50, .66, .80), (.55, .55, 1, 1)],
    'q1': [(.58, .08, .88, .52), (.52, .55, .70, 1), (.50, .45, 1, 1)],
    'q2': [(.10, .13, .42, .55), (.04, .45, .48, 1)],
    'q3': [(.58, .08, .88, .52), (.50, .45, 1, 1)],
    'h1': [(.58, .08, .86, .52), (.50, .45, 1, 1)],
}
FACE = {'A': (.48, .44), 'C_mama': (.35, .28), 'C_papa': (.71, .25), 'E_papa': (.38, .19), 'E_mama': (.70, .23),
        'F_papa': (.37, .24), 'F_mama': (.66, .26), 'H': (.52, .38), 'D': (.56, .43), 'F_phone': (.47, .66), 'n1': (.72, .33), 'n2': (.24, .33), 'm1': (.39, .45), 'm2': (.23, .40), 'm3': (.74, .35), 'm4': (.80, .43), 'k1': (.73, .35), 'k2': (.25, .38), 'k3': (.79, .40), 'q1': (.73, .36), 'q2': (.25, .37), 'q3': (.73, .36), 'h1': (.72, .36)}
PANELS = []   # (box, src_name, map)  map: 元絵の割合 → ページ座標
BUBBLES = []  # (page, box, text)

def extend(src, px):
    """元絵の左右上に px ずつ背景をのばす（端の色をのばしてぼかし、少し明るく）"""
    a = np.asarray(src)
    b = np.pad(a, ((px, 0), (px, px), (0, 0)), mode='edge')
    ext = Image.fromarray(b).filter(ImageFilter.GaussianBlur(18))
    ext = Image.blend(ext, Image.new('RGB', ext.size, (250, 246, 238)), .35)
    ext.paste(src, (px, px))
    return ext

def facep(pg, box, key, at=(.5, .5), zoom=1.0, flip=False, pad=0):
    """顔（FACE）をコマの中の at（0〜1）の位置に置く。pad>0 なら元絵の外側に背景をのばして余白を作る"""
    n = key if key in PEOPLE else key.split('_')[0]; src0 = ap(n); fx, fy = FACE[key]
    if flip:
        src0 = src0.transpose(Image.FLIP_LEFT_RIGHT); fx = 1 - fx
    src = extend(src0, pad) if pad else src0
    ox, oy = pad, pad
    fxp = (fx * src0.width + ox) / src.width; fyp = (fy * src0.height + oy) / src.height
    x0, y0, x1, y1 = box; bw, bh = x1 - x0, y1 - y0
    s = max(bw / src.width, bh / src.height) * zoom; Sw, Sh = src.width * s, src.height * s
    cx = fxp * Sw - (at[0] - .5) * bw; cy = fyp * Sh - (at[1] - .5) * bh
    left = min(max(0, cx - bw / 2), Sw - bw); top = min(max(0, cy - bh / 2), Sh - bh)
    fill_poly(pg, rect(*box), src, focus=(cx / Sw, cy / Sh), zoom=zoom)
    def mp(u, v):
        if flip: u = 1 - u
        return (x0 + (u * src0.width + ox) * s - left, y0 + (v * src0.height + oy) * s - top)
    PANELS.append((pg, box, n, mp))
    return mp

def say(pg, center, t, size=30, to=None, panel=None, margin=16, **kw):
    """吹き出し（v3）：しっぽは必ず話し手（to）へ。コマ（panel）の内側に余白 margin を残して収める"""
    import math
    lines = t.split('\n'); tw = _lines_w(lines, size); th = size * 1.38 * len(lines)
    rx = (tw / 2 + 20) * 1.12; ry = (th / 2 + 16) * 1.18
    x, y = center
    if panel:
        x = min(max(x, panel[0] + margin + rx), panel[2] - margin - rx)
        y = min(max(y, panel[1] + margin + ry), panel[3] - margin - ry)
    box = (x - rx, y - ry, x + rx, y + ry)
    d = ImageDraw.Draw(pg); tip = None
    if to:
        ang = math.atan2(to[1] - y, to[0] - x)
        ex = x + math.cos(ang) * rx; ey = y + math.sin(ang) * ry
        rects = []
        for (p, bx_, n, mpp) in PANELS:
            if p is not pg: continue
            for r in PEOPLE.get(n, []):
                a0, b0 = mpp(r[0], r[1]); a1, b1 = mpp(r[2], r[3])
                rects.append((min(a0, a1), b0, max(a0, a1), b1))
        L = 0
        while L < 60:
            qx, qy = ex + math.cos(ang) * (L + 10), ey + math.sin(ang) * (L + 10)
            if any(r[0] < qx < r[2] and r[1] < qy < r[3] for r in rects): break
            L += 2
        L = max(L, 22)
        tx, ty = ex + math.cos(ang) * L, ey + math.sin(ang) * L
        if panel:
            tx = min(max(tx, panel[0] + 8), panel[2] - 8); ty = min(max(ty, panel[1] + 8), panel[3] - 8)
        tip = (tx, ty)
    # 輪郭は1本：楕円の点を、しっぽの向きの近くだけ先端へなめらかに引き寄せる
    pts = []
    N = 360
    a_t = math.atan2((tip[1] - y) / ry, (tip[0] - x) / rx) if to else None
    wdt = .42
    for i in range(N):
        th = 2 * math.pi * i / N
        px, py = x + rx * math.cos(th), y + ry * math.sin(th)
        if to:
            dth = (th - a_t + math.pi) % (2 * math.pi) - math.pi
            if abs(dth) < wdt:
                g = (1 - abs(dth) / wdt) ** 2.2
                ex0, ey0 = x + rx * math.cos(a_t), y + ry * math.sin(a_t)
                px += (tip[0] - ex0) * g; py += (tip[1] - ey0) * g
        pts.append((px, py))
    sc = 3
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    X0, Y0 = int(min(xs)) - 8, int(min(ys)) - 8; X1, Y1 = int(max(xs)) + 8, int(max(ys)) + 8
    lay = Image.new('RGBA', ((X1 - X0) * sc, (Y1 - Y0) * sc), (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    sp = [((px - X0) * sc, (py - Y0) * sc) for px, py in pts]
    dl.polygon(sp, fill=(255, 255, 255, 255))
    dl.line(sp + [sp[0]], fill=INK + (255,) if len(INK) == 3 else INK, width=4 * sc, joint='curve')
    lay = lay.resize((X1 - X0, Y1 - Y0), Image.LANCZOS)
    pg.paste(lay, (X0, Y0), lay)
    text(pg, (x, y + size * 0.05), t, size, INK)
    BUBBLES.append((pg, box, t.replace('\n', ''), tip))
    return box

def mouth(mp, key, dy=.08):
    fx, fy = FACE[key]
    return mp(fx, fy + dy)

def check(pg, label):
    """吹き出し・ナレーションが人物の四角にかかっていないか（コマの中だけで判定）"""
    bad = []
    for (p, box, n, mp) in PANELS:
        if p is not pg: continue
        for r in PEOPLE.get(n, []):
            rx0, ry0 = mp(r[0], r[1]); rx1, ry1 = mp(r[2], r[3])
            if rx0 > rx1: rx0, rx1 = rx1, rx0
            for (q, bb, t, tail) in BUBBLES:
                if q is not pg: continue
                ix0 = max(bb[0], rx0, box[0]); iy0 = max(bb[1], ry0, box[1])
                ix1 = min(bb[2], rx1, box[2]); iy1 = min(bb[3], ry1, box[3])
                if ix1 - ix0 > 3 and iy1 - iy0 > 3:
                    bad.append((t[:8], n, int(ix1 - ix0), int(iy1 - iy0)))
                if tail and rx0 + 4 < tail[0] < rx1 - 4 and ry0 + 4 < tail[1] < ry1 - 4 and box[0] <= tail[0] <= box[2] and box[1] <= tail[1] <= box[3]:
                    bad.append((t[:8], n, 'しっぽの先が人物の中'))
    print(label, 'かぶり:', bad if bad else 'なし')
    return bad

def nar(pg, xy, t, size=30):
    b = narr(pg, xy, t, size)
    BUBBLES.append((pg, b, t.replace('\n', ''), None))
    return b

def paper():
    random.seed(4)
    im = Image.new('RGB', (W, H), (247, 240, 226))
    noise = Image.effect_noise((W, H), 18).convert('L').filter(ImageFilter.GaussianBlur(1.2))
    tint = Image.new('RGB', (W, H), (228, 216, 192))
    im = Image.composite(im, tint, noise.point(lambda v: 200 + v // 5))
    return im

def card(pg, box, fill='white', outline=INK, w=4, r=28):
    ImageDraw.Draw(pg).rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=w)

def ai_card(pg, box, lines, size=36, label='AI', hl=None, lh=1.5):
    """スマホの画面の代わりの白いカード。lines は (文字, 色, 大きさ) か 文字"""
    card(pg, box, fill='white', outline=INK, w=5, r=30)
    d = ImageDraw.Draw(pg)
    d.text((box[0] + 34, box[1] + 30), label, font=F(26), fill=(120, 120, 120), anchor='lm')
    ys = []
    items = [l if isinstance(l, tuple) else (l, INK, size) for l in lines]
    total = sum(s * lh for _, _, s in items)
    y = (box[1] + 50 + box[3]) / 2 - total / 2
    for t, c, s in items:
        text(pg, (max(box[0] + 44, SAFE + 10), y + s * lh / 2), t, s, c, align='l')
        y += s * lh

def title_box(pg, t, color=NAVY, y0=56, y1=168, size=46):
    card(pg, (SAFE, y0, W - SAFE, y1), fill=(255, 251, 243), outline=color, w=4, r=18)
    text(pg, (W / 2, (y0 + y1) / 2), t, size, color)

def save(k, pg):
    pg.save(f'{OUT}p4_{k}.jpg', quality=92)

# ---------- 1 表紙 ----------
if '1' in which:
    pg = page((251, 246, 236))
    fill_poly(pg, rect(M, M, W - M, 930), ap('A'), focus=(.5, .55), zoom=1.0)
    tag(pg, 'キャリアブレイク実験室 ④', (SAFE, 64), size=30)
    card(pg, (M, 950, W - M, H - M), fill='white', outline=INK, w=5, r=0)
    text(pg, (W / 2, 1020), 'AIが言った「最初の一歩」は、', 46, NAVY)
    text(pg, (W / 2, 1112), '稼ぎ方じゃなかった', 76, ORANGE)
    d = ImageDraw.Draw(pg)
    d.rounded_rectangle((180, 1190, 900, 1266), radius=38, fill=NAVY)
    text(pg, (W / 2, 1229), '15分でできる「自分の棚卸し」', 34, (255, 255, 255))
    save(1, pg)

# ---------- 2 答えが明かされる（右→左・上→下） ----------
if '2' in which:
    pg = page()
    fill_poly(pg, rect(M, M, 400, 610), ap('B'), focus=(.4, .5), zoom=1.15)
    ai_card(pg, (418, M, W - M, 610), [
        ('その条件なら、', INK, 34), ('SNSでもブログでもなく、', INK, 34), ('最初は', INK, 34),
        ('「自分の棚卸し」', ORANGE, 52), ('から始めましょう。', INK, 34)])
    R = (578, 628, W - M, 980); mp = facep(pg, R, 'n1', at=(.70, .45))
    say(pg, (715, 735), 'たなおろし？', 28, to=mouth(mp, 'n1'), panel=R)
    L_ = (M, 628, 560, 980); mp = facep(pg, L_, 'n2', at=(.30, .45))
    say(pg, (448, 760), '稼ぎ方を\n聞いたのに', 28, to=mouth(mp, 'n2'), panel=L_)
    ai_card(pg, (M, 998, W - M, H - M), [
        'あなたのことを知らないまま答えると、', '“よくある誰か”向けの答えしか', '出せません。'], size=38)
    check(pg, 'p2'); save(2, pg)

# ---------- 3 ママに見せる（右→左・上→下） ----------
if '3' in which:
    pg = page()
    T = (M, M, W - M, 520); mp = facep(pg, T, 'm1', at=(.39, .70))
    nar(pg, (SAFE, 58), '次の朝', 30)
    say(pg, (610, 140), 'AIに、こう言われた', 30, to=mouth(mp, 'm1', .02), panel=T)
    R = (548, 538, W - M, 840); mp = facep(pg, R, 'm2', at=(.23, .45))
    say(pg, (905, 690), 'へえ、ちゃんと\n聞いてくるんだ', 28, to=mouth(mp, 'm2'), panel=R)
    L_ = (M, 538, 530, 840); mp = facep(pg, L_, 'm3', at=(.74, .45))
    say(pg, (150, 630), '肩すかし\nだよ…', 30, to=mouth(mp, 'm3'), panel=L_)
    B = (M, 858, W - M, H - M); mp = facep(pg, B, 'm4', at=(.80, .42))
    say(pg, (440, 960), 'でも病院だって、\n問診なしで\n薬は出さないよね', 34, to=mouth(mp, 'm4'), panel=B)
    I = (M + 14, H - M - 230, M + 400, H - M - 14)
    ImageDraw.Draw(pg).rectangle((I[0] - 8, I[1] - 8, I[2] + 8, I[3] + 8), fill='white')
    mp = facep(pg, I, 'm3', at=(.74, .48), zoom=1.2)
    say(pg, (I[0] + 95, I[1] + 110), 'たしかに', 28, to=mouth(mp, 'm3'), panel=I, margin=10)
    check(pg, 'p3'); save(3, pg)

# ---------- 4 解説：なぜ棚卸しから ----------
if '4' in which:
    pg = paper()
    title_box(pg, 'なぜ「棚卸し」からなの？')
    for x0, head, sub, items, col in [(SAFE, '何も伝えない', '“よくある誰か”向け', ['毎日コツコツ', '週10時間'], (120, 120, 120)),
                                      (560, '自分のことを伝える', '“あなた”向け', ['夜1時間でOK', '機械が苦手でもOK'], ORANGE)]:
        x1 = x0 + 430
        card(pg, (x0, 210, x1, 720), fill='white', outline=NAVY, w=4)
        ImageDraw.Draw(pg).rounded_rectangle((x0, 210, x1, 300), radius=28, fill=NAVY)
        ImageDraw.Draw(pg).rectangle((x0, 270, x1, 300), fill=NAVY)
        text(pg, ((x0 + x1) / 2, 255), head, 34, (255, 255, 255))
        text(pg, ((x0 + x1) / 2, 360), '↓', 44, NAVY)
        text(pg, ((x0 + x1) / 2, 440), sub, 38, col)
        for i, it in enumerate(items):
            text(pg, ((x0 + x1) / 2, 540 + i * 70), '「' + it + '」', 34, INK)
    card(pg, (SAFE, 750, W - SAFE, 990), fill=(255, 251, 243), outline=NAVY, w=4)
    text(pg, (W / 2, 870), 'AIは、たくさんの例から\n「この人には、たぶんこれ」を出している。\n材料が少ないと、平均的な答えになる', 34, INK, lh=1.5)
    g = ap('G').resize((340, 340))
    mask = Image.eval(g.convert('L'), lambda v: 0 if v > 246 else 255).filter(ImageFilter.MaxFilter(3))
    pg.paste(g, (W - 360, H - 345), mask)
    say(pg, (420, 1150), '材料を渡すのは、\nこっちの仕事か', 36, to=(820, 1110))
    save(4, pg)

# ---------- 5 夫婦で書き出す（右→左・上→下） ----------
if '5' in which:
    pg = page()
    facep(pg, (M, M, W - M, 450), 'E_papa', at=(.38, .30), zoom=1.0)
    nar(pg, (SAFE - 30, 54), 'その夜。\nタイマー15分', 28)
    R = (566, 468, W - M, 770); mp = facep(pg, R, 'k1', at=(.73, .45))
    say(pg, (680, 600), '得意なこと？\n…ないよ', 28, to=mouth(mp, 'k1'), panel=R)
    L_ = (M, 468, 548, 770); mp = facep(pg, L_, 'k2', at=(.25, .45))
    say(pg, (380, 600), 'ないことは\nないでしょ', 30, to=mouth(mp, 'k2'), panel=L_)
    R = (420, 788, W - M, 1110); mp = facep(pg, R, 'k3', at=(.79, .45))
    say(pg, (590, 940), '人によく\n頼まれることは、\nだいたい\n得意なことだよ', 28, to=mouth(mp, 'k3'), panel=R)
    facep(pg, (M, 788, 402, 1110), 'h1', at=(.6, .5))
    R = (566, 1128, W - M, H - M); mp = facep(pg, R, 'n1', at=(.74, .42))
    say(pg, (690, 1220), '頼まれること', 28, to=mouth(mp, 'n1'), panel=R)
    fill_poly(pg, rect(M, 1128, 548, H - M), ap('E'), focus=(.40, .76), zoom=2.4)
    check(pg, 'p5'); save(5, pg)

# ---------- 6 解説：3つの質問 ----------
if '6' in which:
    pg = paper()
    title_box(pg, '棚卸しの3つの質問')
    rows = [('①', 'これまでやってきたこと', '仕事・家事・趣味。小さくてOK'),
            ('②', '人によく頼まれること', '＝得意なことの手がかり'),
            ('③', 'やりたくないこと・できないこと', '夜ふかし・顔出し・電話 など')]
    for i, (n, h, s) in enumerate(rows):
        y0 = 200 + i * 190; y1 = y0 + 170
        card(pg, (SAFE, y0, W - SAFE, y1), fill='white', outline=NAVY, w=4)
        d = ImageDraw.Draw(pg); d.ellipse((SAFE + 26, y0 + 40, SAFE + 116, y0 + 130), fill=ORANGE)
        text(pg, (SAFE + 71, y0 + 87), n, 46, (255, 255, 255))
        text(pg, (SAFE + 145, y0 + 62), h, 38, NAVY, align='l')
        text(pg, (SAFE + 145, y0 + 122), s, 30, INK, align='l')
    card(pg, (SAFE, 790, W - SAFE, 1000), fill=(255, 248, 236), outline=ORANGE, w=4)
    text(pg, (W / 2, 836), '＋ 条件も書いておく', 34, ORANGE)
    text(pg, (SAFE + 50, 905), '使える時間：夜1時間×週5日＝月20時間', 32, INK, align='l')
    text(pg, (SAFE + 50, 958), '目標：月3万円', 32, INK, align='l')
    g = ap('G').resize((320, 320))
    mask = Image.eval(g.convert('L'), lambda v: 0 if v > 246 else 255).filter(ImageFilter.MaxFilter(3))
    pg.paste(g, (W - 340, H - 325), mask)
    say(pg, (460, 1160), '③が、\n意外と大事', 38, to=(830, 1120))
    save(6, pg)

# ---------- 7 保存用：AIへの質問文 ----------
if '7' in which:
    pg = paper()
    title_box(pg, '保存用｜AIへの質問文', color=ORANGE)
    card(pg, (SAFE, 200, W - SAFE, 1130), fill='white', outline=NAVY, w=5)
    lines = [('今から、私のことを伝えます。', INK), ('', INK),
             ('・これまでの経験：〇〇', INK), ('・人によく頼まれること：〇〇', INK), ('・やりたくないこと：〇〇', INK),
             ('・使える時間：夜1時間×週5日', INK), ('・目標：月3万円', INK), ('', INK),
             ('この条件で、向いている稼ぎ方を', INK), ('3つ教えてください。それぞれ、', INK),
             ('最初の1週間でやることもお願いします。', INK), ('足りない情報があれば、', ORANGE), ('先に質問してください。', ORANGE)]
    y = 262
    for t, c in lines:
        if t:
            text(pg, (SAFE + 50, y), t, 40, c, align='l')
        y += 74 if t else 34
    card(pg, (SAFE, 1160, W - SAFE, 1290), fill=(255, 248, 236), outline=ORANGE, w=4)
    text(pg, (W / 2, 1225), 'ポイント：最後の1文で、\nAIのほうから質問してくれる', 32, INK)
    save(7, pg)

# ---------- 8 AIが質問してくる（右→左・上→下） ----------
if '8' in which:
    pg = page()
    facep(pg, (M, M, W - M, 420), 'F_papa', at=(.37, .42), zoom=1.0)
    nar(pg, (SAFE - 30, 54), 'そのまま送信', 28)
    ai_card(pg, (M, 438, W - M, 800), [
        'ありがとうございます。', '2つだけ質問させてください。',
        ('① スマホとパソコン、どちらで作業しますか？', INK, 33), ('② 顔や名前を出すのは大丈夫ですか？', INK, 33)], size=36)
    R = (548, 818, W - M, 1070); mp = facep(pg, R, 'q1', at=(.73, .45))
    say(pg, (680, 930), '逆に\n質問された', 30, to=mouth(mp, 'q1'), panel=R)
    L_ = (M, 818, 530, 1070); mp = facep(pg, L_, 'q2', at=(.25, .45))
    say(pg, (400, 930), 'まるで\n面接だね', 30, to=mouth(mp, 'q2'), panel=L_)
    B = (M, 1088, W - M, H - M); mp = facep(pg, B, 'q3', at=(.73, .55))
    say(pg, (330, 1200), 'パソコン。\n顔は出したくない', 34, to=mouth(mp, 'q3', .10), panel=B)
    check(pg, 'p8'); save(8, pg)

# ---------- 9 引き：3つの稼ぎ方（伏せる・右→左） ----------
if '9' in which:
    pg = page()
    fill_poly(pg, rect(630, M, W - M, 330), ap('A'), focus=(.80, .64), zoom=2.6)
    sfx(pg, (735, 105), 'ピコン', 60)
    facep(pg, (M, M, 612, 330), 'A', at=(.42, .52), zoom=1.45)
    card(pg, (M, 348, W - M, 960), fill='white', outline=INK, w=5, r=30)
    d = ImageDraw.Draw(pg)
    d.text((M + 34, 378), 'AI', font=F(26), fill=(120, 120, 120), anchor='lm')
    text(pg, (SAFE + 10, 450), 'あなたに向いている稼ぎ方を、', 36, INK, align='l')
    text(pg, (SAFE + 10, 506), '3つ考えました。', 36, INK, align='l')
    for i in range(3):
        y = 600 + i * 115
        text(pg, (M + 60, y), f'{"①②③"[i]}', 40, NAVY, align='l')
        d.rounded_rectangle((M + 130, y - 32, W - M - 60, y + 32), radius=10, fill=(52, 52, 60))
        text(pg, ((M + 130 + W - M - 60) / 2, y), '？？？？？？', 34, (200, 200, 210))
    B = (M, 978, W - M, H - M); mp = facep(pg, B, 'h1', at=(.72, .50))
    say(pg, (300, 1070), '……3つめ、\nなんで？', 36, to=mouth(mp, 'h1'), panel=B)
    nar(pg, (SAFE, 1244), '3つめは、思いもしないものだった', 26)
    check(pg, 'p9'); save(9, pg)

# ---------- 10 締め ----------
if '10' in which:
    pg = page((251, 246, 236))
    card(pg, (M, M, W - M, H - M), fill='white', outline=INK, w=5, r=18)
    ep3 = Image.open('p3_10.jpg').convert('RGB').crop((250, 120, 830, 600))
    pg.paste(ep3.resize((580, 480)), (250, 80))
    text(pg, (W / 2, 640), 'AIに聞く前に、\nまず自分を教える', 56, NAVY, lh=1.4)
    card(pg, (SAFE + 20, 780, W - SAFE - 20, 1000), fill=(255, 248, 236), outline=NAVY, w=3, r=18)
    text(pg, (W / 2, 845), '次回', 32, ORANGE)
    text(pg, (W / 2, 920), 'AIが出した「3つの稼ぎ方」を公開', 38, INK)
    text(pg, (W / 2, 1060), '保存しておくと、あとで見返せます', 32, INK)
    d = ImageDraw.Draw(pg)
    d.rectangle((M + 3, 1130, W - M - 3, H - M - 3), fill=NAVY)
    text(pg, (W / 2, 1222), 'フォローで、キャリアブレイク中の\nお金と時間のヒントを発信中', 34, (255, 255, 255))
    save(10, pg)
print('done', which)
