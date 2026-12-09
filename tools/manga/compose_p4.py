"""インスタ漫画 第4話「AIが言った『最初の一歩』は、稼ぎ方じゃなかった」（12/9）
型：claude/インスタ漫画_コマ割りと情報量.md（四角いコマ・左上→右下・大小差・反応・引き）
Museの条件（12/9 01:24）：具体例を実話にしない／質問文は大きく／文字は左右90px以上内側／投稿文とハッシュタグ必須
"""
import sys, random
from PIL import Image, ImageDraw, ImageFilter
from panel import *
A = 'art/'
OUT = 'out/'
M = 36; G = 18; SAFE = 90
which = sys.argv[1:] or [str(i) for i in range(1, 11)]
RED = (178, 74, 60)

def ap(n):
    return Image.open(A + n + '.png').convert('RGB')


FACE = {'A': (.48, .47), 'C_mama': (.35, .33), 'C_papa': (.72, .28), 'E_papa': (.38, .25), 'E_mama': (.70, .25),
        'F_papa': (.37, .30), 'F_mama': (.65, .30), 'H': (.52, .42), 'D': (.55, .46), 'F_phone': (.47, .66)}

def facep(pg, box, key, at=(.5, .5), zoom=1.0, flip=False):
    """顔（FACE）をコマの中の at（0〜1）の位置に置いて絵を入れる"""
    n = key.split('_')[0]; src = ap(n); fx, fy = FACE[key]
    x0, y0, x1, y1 = box; bw, bh = x1 - x0, y1 - y0
    s = max(bw / src.width, bh / src.height) * zoom; Sw, Sh = src.width * s, src.height * s
    cx = fx * Sw - (at[0] - .5) * bw; cy = fy * Sh - (at[1] - .5) * bh
    return fill_poly(pg, rect(*box), src, focus=(cx / Sw, cy / Sh), zoom=zoom, flip=flip)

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

# ---------- 2 答えが明かされる ----------
if '2' in which:
    pg = page()
    fill_poly(pg, rect(M, M, 400, 610), ap('B'), focus=(.4, .5), zoom=1.15)
    ai_card(pg, (418, M, W - M, 610), [
        ('その条件なら、', INK, 34), ('SNSでもブログでもなく、', INK, 34), ('最初は', INK, 34),
        ('「自分の棚卸し」', ORANGE, 52), ('から始めましょう。', INK, 34)])
    facep(pg, (M, 628, 530, 980), 'A', at=(.72, .62), zoom=2.0)
    bubble(pg, (190, 720), '……\nたなおろし？', 32, tail=(300, 780))
    facep(pg, (548, 628, W - M, 980), 'H', at=(.32, .62), zoom=1.3)
    bubble(pg, (880, 760), 'いや、\n稼ぎ方を\n聞いたんだ\nけど…', 30, tail=(780, 820))
    ai_card(pg, (M, 998, W - M, H - M), [
        'あなたのことを知らないまま答えると、', '“よくある誰か”向けの答えしか', '出せません。'], size=38)
    save(2, pg)

# ---------- 3 ママに見せる ----------
if '3' in which:
    pg = page()
    m = fill_poly(pg, rect(M, M, W - M, 470), ap('C'), focus=(.5, .42), zoom=1.0)
    narr(pg, (SAFE, 58), '次の朝', 30)
    bubble(pg, (900, 330), 'AIに、\nこう言われた', 30, tail=(800, 200))
    facep(pg, (M, 488, 530, 790), 'D', at=(.30, .62), zoom=1.6)
    bubble(pg, (380, 590), 'へえ、\nちゃんと\n聞いてくる\nんだ', 30, tail=(260, 640))
    facep(pg, (548, 488, W - M, 790), 'C_papa', at=(.66, .60), zoom=2.2)
    bubble(pg, (690, 600), '肩すかし\nだよ…', 32, tail=(820, 640))
    facep(pg, (M, 808, W - M, H - M), 'D', at=(.36, .64), zoom=1.1)
    bubble(pg, (770, 930), 'でも病院だって、\n問診なしで\n薬は出さないよね', 36, tail=(560, 1010))
    facep(pg, (W - M - 300, H - M - 230, W - M, H - M), 'C_papa', at=(.5, .55), zoom=2.4)
    bubble(pg, (W - 190, H - 290), '……たしかに', 28, tail=(W - 190, H - 232))
    save(3, pg)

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
    bubble(pg, (420, 1150), '材料を渡すのは、\nこっちの仕事か', 36, tail=(690, 1150))
    save(4, pg)

# ---------- 5 夫婦で書き出す ----------
if '5' in which:
    pg = page()
    fill_poly(pg, rect(M, M, W - M, 450), ap('E'), focus=(.5, .5), zoom=1.0)
    narr(pg, (SAFE, 372), 'その夜。タイマー15分', 30)
    facep(pg, (M, 468, 530, 770), 'E_papa', at=(.70, .60), zoom=2.2)
    bubble(pg, (175, 600), '得意な\nこと？\n…ないよ', 30, tail=(280, 640))
    facep(pg, (548, 468, W - M, 770), 'E_mama', at=(.32, .60), zoom=2.3)
    bubble(pg, (890, 610), 'ないことは\nないでしょ', 30, tail=(780, 640))
    facep(pg, (M, 788, 470, 1110), 'E_papa', at=(.45, .72), zoom=2.0)
    facep(pg, (488, 788, W - M, 1110), 'D', at=(.58, .58), zoom=1.7)
    bubble(pg, (330, 870), '人によく頼まれることは、\nだいたい\n得意なことだよ', 34, tail=(640, 930))
    facep(pg, (M, 1128, 620, H - M), 'E_papa', at=(.30, .45), zoom=1.9)
    bubble(pg, (470, 1220), '頼まれる\nこと…', 30, tail=(330, 1250))
    fill_poly(pg, rect(638, 1128, W - M, H - M), ap('E'), focus=(.38, .74), zoom=2.4)
    save(5, pg)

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
    bubble(pg, (440, 1160), '③が、\n意外と大事', 38, tail=(690, 1170))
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

# ---------- 8 AIが質問してくる ----------
if '8' in which:
    pg = page()
    fill_poly(pg, rect(M, M, W - M, 420), ap('F'), focus=(.5, .45), zoom=1.0)
    narr(pg, (SAFE, 58), '書き出した内容を、そのまま送信', 30)
    ai_card(pg, (M, 438, W - M, 800), [
        'ありがとうございます。', '2つだけ質問させてください。',
        ('① スマホとパソコン、どちらで作業しますか？', INK, 33), ('② 顔や名前を出すのは大丈夫ですか？', INK, 33)], size=36)
    facep(pg, (M, 818, 530, 1070), 'F_papa', at=(.70, .58), zoom=2.3)
    bubble(pg, (180, 940), '質問して\nきた…', 30, tail=(290, 960))
    facep(pg, (548, 818, W - M, 1070), 'F_mama', at=(.32, .58), zoom=2.3)
    bubble(pg, (890, 940), '面接\nみたい\nだね', 30, tail=(780, 960))
    facep(pg, (M, 1088, W - M, H - M), 'F_phone', at=(.62, .5), zoom=2.2)
    bubble(pg, (300, 1170), 'パソコン。\n顔は出したくない', 32, tail=(430, 1230))
    save(8, pg)

# ---------- 9 引き：3つの稼ぎ方（伏せる） ----------
if '9' in which:
    pg = page()
    fill_poly(pg, rect(M, M, 450, 330), ap('A'), focus=(.75, .6), zoom=2.6)
    sfx(pg, (250, 120), 'ピコン', 64)
    facep(pg, (468, M, W - M, 330), 'A', at=(.5, .55), zoom=1.8)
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
    facep(pg, (M, 978, W - M, H - M), 'H', at=(.66, .52), zoom=1.0)
    bubble(pg, (270, 1080), '……3つめ、\nなんで？', 36, tail=(420, 1120))
    narr(pg, (SAFE, 1230), '3つめは、思いもしないものだった', 30)
    save(9, pg)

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
