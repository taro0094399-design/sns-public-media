"""インスタ漫画 第3話（作り直し・12/8）
変えたこと：コマの大小差・斜めのコマ・アップと引き・反応のコマ・無言のコマ・ページ末の引き。
情報：月3万円の内訳、使える時間と時給の計算、夫婦のルール、給付金と税の確認、AIへの実際の質問文。
"""
import sys
from PIL import Image, ImageDraw
from panel import *
from typeset import finish
P = 'p3b/'
OUT = 'p3d/'
which = sys.argv[1:] or [str(i) for i in range(1, 11)]
pages = {}
M = 36; G = 18  # ページの外側の余白・コマの間

def ap(name):
    return Image.open(P + name).convert('RGB')

# ---------- 1 表紙 ----------
if '1' in which:
    pg = page()
    fill_poly(pg, rect(M, M, W - M, 1000), ap('../p3/r31.png'), focus=(.5, .42), zoom=1.0)
    tag(pg, 'キャリアブレイク実験室 ③', (M + 24, M + 24))
    d = ImageDraw.Draw(pg)
    d.rectangle((M, 1018, W - M, H - M), fill=CREAM, outline=INK, width=5)
    text(pg, (W / 2, 1082), '休みながら、', 50, NAVY)
    text(pg, (W / 2, 1168), 'ちょっとの余裕をつくるには？', 60, ORANGE)
    d.rounded_rectangle((250, 1222, 830, 1282), radius=30, fill=NAVY)
    text(pg, (W / 2, 1253), '目標は月3万円。夫婦で作戦会議', 30, (255, 255, 255))
    pages['1'] = pg

# ---------- 2 切り出し ----------
if '2' in which:
    pg = page()
    # A 横長の引き（場面）
    m = fill_poly(pg, rect(M, M, W - M, 420), ap('r32_1_c.png'), focus=(.5, .5))
    narr(pg, (M + 18, M + 18), '次の日の昼', 30)
    bubble(pg, (560, 120), '副業、ちょっと\nやってみようかな', 34, tail=(420, 210))
    # B・C 小さい2コマ（反応のアップ）斜めの切れ目
    fill_poly(pg, rect(M, 438, 530, 760), ap('r32_3_c.png'), focus=(.5, .42), zoom=1.25)
    bubble(pg, (170, 540), 'え、急に？', 36, tail=(250, 610))
    fill_poly(pg, rect(548, 438, W - M, 760), ap('r32_2_c.png'), focus=(.38, .56), zoom=1.7)
    bubble(pg, (700, 500), '月100万とか\nじゃなくて', 28, tail=(760, 580))
    # D 大ゴマ（想像の雲）
    fill_poly(pg, rect(M, 778, W - M, H - M), ap('r32_2_c.png'), focus=(.5, .45), zoom=1.05)
    bubble(pg, (235, 1232), '焼肉とか、旅行とか…\nそれくらいでいい', 30, tail=(330, 1150), shape='round')
    # E 小さな差し込み（次のページへの引き）
    fill_poly(pg, rect(W - M - 300, H - M - 220, W - M, H - M), ap('r32_1_c.png'), focus=(.74, .40), zoom=1.9)
    bubble(pg, (W - M - 150, H - M - 260), '……それ、\n具体的にいくら？', 28, tail=(W - M - 120, H - M - 200), shape='round')
    pages['2'] = pg

# ---------- 3 数字で書き出す ----------
if '3' in which:
    pg = page()
    fill_poly(pg, rect(M, M, W - M, 360), ap('g3.png'), focus=(.5, .5))
    narr(pg, (M + 18, M + 18), 'ノートに書き出してみた', 30)
    # ノートのコマ（コードで描く）
    flat(pg, rect(M, 378, W - M, 900), (255, 253, 246))
    d = ImageDraw.Draw(pg)
    for yy in range(470, 890, 56):
        d.line((M + 30, yy, W - M - 30, yy), fill=(214, 226, 238), width=2)
    text(pg, (W / 2, 430), 'やりたいこと（1か月あたり）', 38, NAVY)
    rows = [('焼肉（月1回）', '10,000円'), ('娘へのプレゼントの積立', '5,000円'), ('家族旅行の積立（年18万円）', '15,000円')]
    y = 540
    for a, b in rows:
        text(pg, (M + 60, y), a, 36, INK, align='l'); text(pg, (W - M - 230, y), b, 40, INK, align='l'); y += 84
    d.line((M + 50, y - 30, W - M - 50, y - 30), fill=INK, width=4)
    text(pg, (M + 60, y + 20), '合計', 40, INK, align='l'); text(pg, (W - M - 300, y + 20), '月30,000円', 48, ORANGE, align='l')
    # 下段：時間の計算＋反応
    flat(pg, rect(M, 918, 690, H - M), (238, 243, 250))
    text(pg, (363, 975), '使える時間は？', 36, NAVY)
    text(pg, (363, 1052), '夜の1時間 × 週5日', 38, INK)
    text(pg, (363, 1112), '＝ 月20時間', 38, INK)
    text(pg, (363, 1200), '3万円 ÷ 20時間 ＝ 時給1,500円', 34, ORANGE)
    text(pg, (363, 1262), '※ひと月を4週で計算', 22, (110, 110, 110))
    fill_poly(pg, rect(708, 918, W - M, H - M), ap('r35_1_c.png'), focus=(.30, .45), zoom=2.1)
    bubble(pg, (880, 1000), '時給1,500円…\nけっこう\n高くない？', 28, tail=(860, 1080), shape='round')
    pages['3'] = pg

# ---------- 4 深い会話（心配と、夫婦のルール） ----------
if '4' in which:
    pg = page()
    fill_poly(pg, rect(M, M, W - M, 400), ap('g1.png'), focus=(.55, .40), zoom=1.15)
    bubble(pg, (260, 150), '夜ふかしして\n体をこわしたら\n意味ないよ', 34, tail=(430, 250))
    # 無言の間（小さい・引き）
    fill_poly(pg, rect(M, 418, 380, 690), ap('r37_2.png'), focus=(.42, .45), zoom=1.6)
    sfx(pg, (290, 480), '……', 52, (255, 255, 255), 0)
    # 斜めの決意のコマ
    fill_poly(pg, rect(398, 418, W - M, 690), ap('g2.png'), focus=(.5, .28), zoom=1.25)
    bubble(pg, (560, 500), 'だから\nルールを決める', 30, tail=(650, 560), shape='round')
    # ルール（コード）
    flat(pg, rect(M, 708, W - M, 960), CREAM)
    text(pg, (W / 2, 764), '夫婦で決めたルール', 38, NAVY)
    for i, t in enumerate(['① 23時には寝る（1日1時間まで）', '② 子どもが起きたら、その日は終わり', '③ 日曜の夜に、夫婦で5分ふり返る']):
        text(pg, (M + 70, 830 + i * 52), t, 34, INK, align='l')
    # 反応（笑い合う）
    fill_poly(pg, rect(M, 978, W - M, H - M), ap('g4.png'), focus=(.62, .40), zoom=1.0)
    bubble(pg, (905, 1075), 'それならいいよ。\n私にも週1回\n1時間ちょうだいね', 26, tail=(720, 1100), shape='round')
    pages['4'] = pg


# ---------- 5 考え方3つ（図解・具体例つき） ----------
if '5' in which:
    pg = page(CREAM)
    tag(pg, 'キャリアブレイク実験室 ③', (48, 40))
    text(pg, (W / 2, 160), '「ちょっとの余裕」の考え方', 58, NAVY)
    d = ImageDraw.Draw(pg)
    d.line((300, 215, 780, 215), fill=ORANGE, width=6)
    items = [('1', '休む時間を、使い切らない', '1日1時間・週5日まで。\n睡眠と家族の時間を先に確保する'),
             ('2', '最初に作って、手がかからないもの', '一度作れば、何度も使える文章や仕組み。\n毎日の作業時間に比例しない'),
             ('3', '小さな収入を、組み合わせる', '月1万円×3つ。\n1つ止まっても、ゼロにならない')]
    y = 270
    for n, h, b in items:
        d.rounded_rectangle((60, y, W - 60, y + 250), radius=24, fill='white', outline=INK, width=4)
        d.ellipse((90, y + 40, 190, y + 140), fill=ORANGE)
        text(pg, (140, y + 92), n, 56, (255, 255, 255))
        text(pg, (220, y + 82), h, 42, NAVY, align='l')
        text(pg, (220, y + 185), b, 32, INK, align='l', lh=1.5)
        y += 275
    fill_poly(pg, rect(W - 300, H - 230, W - 48, H - 40), ap('g2.png'), focus=(.5, .3), zoom=1.6)
    bubble(pg, (400, H - 135), '目標は「月3万円」。\nいきなり大きく狙わない', 32, tail=(780, H - 120), shape='round')
    pages['5'] = pg

# ---------- 6 始める前の確認（具体的な数字） ----------
if '6' in which:
    pg = page((241, 245, 250))
    tag(pg, 'キャリアブレイク実験室 ③', (48, 40))
    text(pg, (W / 2, 160), '始める前に、ここだけは確認', 56, NAVY)
    d = ImageDraw.Draw(pg)
    rows = [('育児休業給付金', '休業中に働けるのは、月10日まで\n（10日を超えるなら80時間まで）'),
            ('働き方', '毎週決まった日に働くような形は\n「休業」と見なされないことがある'),
            ('会社からの賃金', '休業中に会社から賃金が出ると\n給付が減る・止まることがある'),
            ('会社のルール', '副業ができるか、就業規則を先に確認'),
            ('税金', '副業の所得が年20万円を超えたら確定申告。\n20万円以下でも、住民税の申告は必要')]
    y = 240
    for h, b in rows:
        hh = 196 if '\n' in b else 140
        d.rounded_rectangle((60, y, W - 60, y + hh), radius=18, fill='white', outline=(52, 70, 107), width=3)
        d.rounded_rectangle((60, y, 330, y + hh), radius=18, fill=NAVY)
        d.rectangle((300, y, 330, y + hh), fill=NAVY)
        text(pg, (195, y + hh / 2), h.replace('育児休業給付金', '育児休業\n給付金').replace('会社からの賃金', '会社からの\n賃金'), 30, (255, 255, 255))
        text(pg, (360, y + hh / 2), b, 32, INK, align='l', lh=1.45)
        y += hh + 18
    text(pg, (W / 2, H - 70), '※2026年12月時点。くわしくは、ハローワーク・勤め先・税務署へ', 24, (100, 100, 100))
    pages['6'] = pg

# ---------- 7 AIを思いつく（引き→寄り→反応） ----------
if '7' in which:
    pg = page()
    m = fill_poly(pg, rect(M, M, W - M, 360), ap('r35_1_c.png'), focus=(.5, .5))
    bubble(pg, (720, 120), '正直、機械は\n苦手なんだけど…', 34, tail=(560, 190))
    # 大ゴマの寄り（ひらめき）＋斜め
    fill_poly(pg, rect(M, 378, W - M, 880), ap('r35_2_c.png'), focus=(.42, .5), zoom=1.25)
    sfx(pg, (930, 470), 'ハッ', 60, ORANGE, 7)
    bubble(pg, (250, 520), '最近のAIに\n手伝ってもらったら\nできるかもしれない', 34, tail=(430, 600))
    # 反応（応援）小
    fill_poly(pg, rect(M, 898, 560, H - M), ap('r35_3_c.png'), focus=(.55, .5), zoom=1.5)
    bubble(pg, (190, 960), 'いいじゃん、\nやってみたら？', 28, tail=(300, 1030), shape='round')
    fill_poly(pg, rect(578, 898, W - M, H - M), ap('g4.png'), focus=(.5, .45), zoom=1.3)
    narr(pg, (600, 1210), 'その夜、さっそく', 30)
    pages['7'] = pg

# ---------- 8 夜、質問を打ちこむ ----------
if '8' in which:
    pg = page((20, 22, 34))
    fill_poly(pg, rect(M, M, W - M, 330), ap('r36_1.png'), focus=(.5, .5), border=5)
    narr(pg, (M + 18, M + 18), '妻と娘が寝たあと', 30)
    fill_poly(pg, [(M, 348), (420, 348), (420, 760), (M, 760)], ap('r36_2.png'), focus=(.45, .5), zoom=1.6)
    # スマホの画面（コードで描く）
    d = ImageDraw.Draw(pg)
    d.rounded_rectangle((438, 348, W - M, 960), radius=36, fill=(250, 250, 250), outline=INK, width=5)
    text(pg, (741, 395), 'AIに相談', 28, (120, 120, 120))
    d.rounded_rectangle((470, 440, W - 60, 900), radius=26, fill=(222, 236, 255))
    text(pg, (495, 500), '育休中のパパです。', 32, INK, align='l')
    text(pg, (495, 580), '夜1時間・週5日で、\n月3万円をつくりたいです。', 32, INK, align='l', lh=1.5)
    text(pg, (495, 700), '機械は苦手です。', 32, INK, align='l')
    text(pg, (495, 790), '何から始めればいいですか？', 32, INK, align='l')
    fill_poly(pg, rect(M, 778, 420, 960), ap('r36_3.png'), focus=(.55, .55), zoom=1.4)
    sfx(pg, (300, 860), 'ポチ', 50, ORANGE, 6)
    # 無言の間（真っ暗の横長）
    flat(pg, rect(M, 978, W - M, H - M), (8, 9, 16))
    text(pg, (W / 2, 1110), '送信。', 40, (230, 230, 230))
    text(pg, (W / 2, 1200), '……返事が来るまでの30秒が、やけに長い。', 32, (180, 180, 190))
    pages['8'] = pg

# ---------- 9 ピコン → まさかの答え（引き） ----------
if '9' in which:
    pg = page()
    fill_poly(pg, rect(M, M, 520, 330), ap('r37_1.png'), focus=(.3, .6), zoom=1.5)
    sfx(pg, (300, 120), 'ピコン', 58, ORANGE, 7)
    fill_poly(pg, rect(538, M, W - M, 330), ap('r37_2.png'), focus=(.5, .5), zoom=1.4)
    narr(pg, (120, 348), '返ってきた答えは、思っていたのとまったく違った', 32)
    # AIの返事（コードで描く・一部だけ見せる）
    d = ImageDraw.Draw(pg)
    d.rounded_rectangle((M, 430, W - M, 840), radius=30, fill=(245, 245, 245), outline=INK, width=5)
    text(pg, (90, 490), 'AI', 30, (120, 120, 120), align='l')
    text(pg, (90, 570), 'その条件なら、SNSでもブログでもなく', 36, INK, align='l')
    text(pg, (90, 650), '最初は「 ', 36, INK, align='l')
    d.rounded_rectangle((260, 618, 940, 684), radius=10, fill=(60, 60, 60))
    text(pg, (600, 652), '??????????', 34, (200, 200, 200))
    text(pg, (90, 760), 'から始めましょう。', 36, INK, align='l')
    # 大ゴマの驚き
    fill_poly(pg, [(M, 858), (W - M, 858), (W - M, H - M), (M, H - M)], ap('r37_3_c.png'), focus=(.45, .42), zoom=1.15)
    bubble(pg, (790, 960), '……え？', 48, tail=(700, 1040))
    pages['9'] = pg

# ---------- 10 引き・案内 ----------
if '10' in which:
    pg = Image.open('p3/c8.png').convert('RGB')
    d = ImageDraw.Draw(pg)
    d.rectangle((90, 860, 990, 1100), fill='white')
    d.rounded_rectangle((110, 880, 970, 1080), radius=18, fill=(255, 248, 236), outline=NAVY, width=3)
    text(pg, (W / 2, 935), 'AIが選んだ「最初の稼ぎ方」は…', 38, NAVY)
    text(pg, (W / 2, 1015), '続きはnoteで（プロフィールのリンクから）', 32, INK)
    pages['10'] = pg

# ---------- 説明ページは第1・2話と同じ形式（絵の入った説明ページ＋文字）に差し替え（12/8 12:18 ユーザー指摘） ----------
def expl(src):
    return Image.open(P + src).convert('RGB')
if '3' in which:
    im = expl('x1.png')
    text(im, (448, 104), '月3万円、書き出してみた', 40, NAVY)
    text(im, (255, 410), 'やりたいこと（1か月）', 22, NAVY)
    y = 470
    for a, b in [('焼肉（月1回）', '10,000円'), ('娘へのプレゼント', '5,000円'), ('家族旅行の積立', '15,000円'), ('（年18万円）', '')]:
        text(im, (92, y), a, 21, INK, align='l'); text(im, (318, y), b, 21, INK, align='l'); y += 56
    ImageDraw.Draw(im).line((92, y - 14, 420, y - 14), fill=INK, width=3)
    text(im, (92, y + 24), '合計', 22, INK, align='l'); text(im, (262, y + 24), '月30,000円', 30, ORANGE, align='l')
    text(im, (632, 410), '使える時間は？', 22, NAVY)
    text(im, (470, 480), '夜の1時間', 22, INK, align='l'); text(im, (470, 536), '× 週5日', 22, INK, align='l')
    text(im, (470, 592), '＝ 月20時間', 24, INK, align='l')
    text(im, (470, 680), '3万円 ÷ 20時間', 22, INK, align='l')
    text(im, (470, 736), '＝ 時給1,500円', 28, ORANGE, align='l')
    text(im, (470, 790), '※ひと月を4週で計算', 15, (110, 110, 110), align='l')
    bubble(im, (470, 990), '時給1,500円って、\nけっこう高くない？', 22, tail=(640, 1000), shape='round')
    pages['3'] = finish(im)
if '5' in which:
    im = expl('x2.png')
    text(im, (448, 104), '「ちょっとの余裕」の考え方', 38, NAVY)
    rows = [('休む時間を、使い切らない', '1日1時間・週5日まで。睡眠と家族が先'), ('最初に作って、手がかからないもの', '一度作れば、何度も使える文章や仕組み'), ('小さな収入を、組み合わせる', '月1万円×3つ。1つ止まってもゼロにならない')]
    for (h, b), y in zip(rows, [442, 635, 830]):
        text(im, (222, y - 18), h, 25, NAVY, align='l')
        text(im, (222, y + 24), b, 18, INK, align='l')
    bubble(im, (330, 1010), '目標は「月3万円」。\nいきなり大きく狙わない', 22, tail=(600, 1000), shape='round')
    pages['5'] = finish(im)
if '6' in which:
    im = expl('x3.png')
    text(im, (448, 104), '始める前に、ここだけは確認', 38, (178, 74, 60))
    rows = ['育児休業給付金：休業中に働けるのは月10日まで\n（10日を超えるなら80時間まで）',
            '毎週決まった日に働くような形は、\n「休業」と見なされないことがある',
            '休業中に会社から賃金が出ると、\n給付が減る・止まることがある',
            '副業ができるか、会社の就業規則を先に確認',
            '副業の所得が年20万円を超えたら確定申告。\n20万円以下でも住民税の申告は必要']
    for t, (y0, y1) in zip(rows, [(216, 344), (368, 500), (522, 652), (676, 806), (828, 958)]):
        text(im, (196, (y0 + y1) / 2), t, 20, INK, align='l', lh=1.45)
    text(im, (448, 1038), '※2026年12月時点。くわしくは、ハローワーク・勤め先・税務署へ', 18, NAVY)
    pages['6'] = finish(im)

for k, p in pages.items():
    p.save(f'{OUT}final_{k}.jpg', quality=92)
print(sorted(pages))
