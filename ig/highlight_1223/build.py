#!/usr/bin/env python3
# Instagramハイライトの中身（ストーリー 1080×1920）事例・見本・料金・よくある質問 12/23
from playwright.sync_api import sync_playwright
D='/home/claude/ig1223'
G='#CBA65C'; BK='#0B0B0B'
F=lambda p:f'file://{D}/{p}'
css=f'''
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:"Noto Sans CJK JP",sans-serif;background:#555}}
.s{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{BK};color:#fff;margin:20px}}
.frame{{position:absolute;left:36px;right:36px;top:200px;bottom:220px;border:2px solid rgba(203,166,92,.32)}}
.hd{{position:absolute;left:0;right:0;top:250px;display:flex;justify-content:center;align-items:center;gap:16px;font-size:32px;font-weight:700;color:#bfb7a6}}
.hd img{{width:46px;height:46px;background:#fff;border-radius:9px;padding:5px}}
.in{{position:absolute;left:90px;right:90px;top:330px;bottom:270px;display:flex;flex-direction:column}}
.serif{{font-family:"Noto Serif CJK JP",serif;font-weight:900}}
.g{{color:{G}}}
.tag{{align-self:flex-start;border:3px solid {G};color:{G};font-size:38px;font-weight:700;padding:8px 26px;letter-spacing:.06em}}
h1{{font-size:86px;line-height:1.18;margin-top:24px}}
h2{{font-size:80px;line-height:1.2;margin-top:26px}}
.lead{{font-size:46px;font-weight:700;line-height:1.55;margin-top:30px;color:#efe8da}}
.box{{border:3px solid {G};border-radius:22px;padding:24px 30px;margin-top:30px}}
.box p{{font-size:44px;font-weight:700;line-height:1.55}}
.box p b{{color:{G}}}
.chk{{list-style:none;margin-top:6px}}
.chk li{{font-size:44px;font-weight:700;line-height:1.45;padding-left:64px;position:relative;margin-top:18px}}
.chk li:before{{content:"";position:absolute;left:0;top:12px;width:40px;height:40px;border-radius:50%;background:{G}}}
.chk li:after{{content:"";position:absolute;left:12px;top:22px;width:14px;height:8px;border-left:5px solid {BK};border-bottom:5px solid {BK};transform:rotate(-45deg)}}
.pg{{position:absolute;right:90px;top:250px;font-size:30px;font-weight:700;color:{G}}}
.shot{{width:100%;max-height:600px;object-fit:cover;object-position:top;border-radius:18px;display:block;margin-top:28px}}
.cap{{font-size:42px;font-weight:700;line-height:1.55;margin-top:24px;color:#efe8da}}
.url{{font-size:34px;color:{G};font-weight:700;margin-top:18px}}
.cta{{margin-top:auto;background:{G};color:{BK};border-radius:22px;padding:24px 30px}}
.cta b{{display:block;white-space:nowrap;font-size:40px;font-weight:900;line-height:1.4}}
.cta span{{display:block;font-size:38px;font-weight:700;line-height:1.5;margin-top:8px}}
.phones{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px 34px;margin-top:28px}}
.ph{{text-align:center}}
.ph img{{width:100%;height:390px;object-fit:cover;object-position:top;border-radius:26px;border:6px solid #2a261e;display:block}}
.ph p{{font-size:40px;font-weight:900;margin-top:10px}}
.list{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;margin-top:30px}}
.list div{{border:3px solid rgba(203,166,92,.7);border-radius:16px;padding:16px 10px;text-align:center;font-size:40px;font-weight:900;white-space:nowrap}}
.list div.w{{grid-column:1/-1}}
.plans{{margin-top:36px;display:flex;flex-direction:column;gap:22px}}
.pl{{border:3px solid rgba(203,166,92,.6);border-radius:20px;padding:24px 34px;display:flex;justify-content:space-between;align-items:center}}
.pl.hi{{border-color:{G};background:#1c1810}}
.pl .n{{font-size:46px;font-weight:900}}
.pl .n small{{display:block;font-size:30px;font-weight:700;color:#bfb7a6;margin-top:4px}}
.pl .v{{font-size:76px;font-weight:900;color:{G};white-space:nowrap}}
.pl .v span{{font-size:34px;color:#fff;margin-left:4px}}
.note{{font-size:34px;font-weight:700;color:#bfb7a6;line-height:1.6;margin-top:26px}}
.vs{{display:grid;grid-template-columns:minmax(0,1fr) 80px minmax(0,1fr);align-items:center;margin-top:40px}}
.vs .c{{border:3px solid #6b6252;border-radius:22px;padding:30px 10px;text-align:center}}
.vs .c.m{{border-color:{G};background:#1c1810}}
.vs .c small{{display:block;font-size:34px;font-weight:700;color:#bfb7a6}}
.vs .c b{{display:block;font-size:84px;font-weight:900;line-height:1.15;margin-top:8px}}
.vs .c.m b{{color:{G}}}
.vs .c em{{display:block;font-style:normal;font-size:32px;font-weight:700;margin-top:6px}}
.vs .ar{{text-align:center;font-size:60px;color:{G};font-weight:900}}
.qa{{margin-top:44px}}
.q{{font-size:52px;font-weight:900;line-height:1.4;display:flex;gap:20px}}
.q i,.a i{{font-style:normal;flex:none;width:76px;height:76px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:44px;font-family:"Noto Serif CJK JP",serif}}
.q i{{background:{G};color:{BK}}}
.a{{font-size:42px;font-weight:700;line-height:1.6;display:flex;gap:20px;margin-top:20px;color:#efe8da}}
.a i{{border:3px solid {G};color:{G}}}
.a small{{display:block;font-size:34px;color:#bfb7a6;margin-top:8px;line-height:1.55}}
.nw{{white-space:nowrap}}
.sep{{height:2px;background:rgba(203,166,92,.5);margin:46px 0 0}}
'''
logo=f'<img src="{F("logo.png")}">'
def S(id,body,pg=''):
    return f'<div class="s" id="{id}"><div class="frame"></div><div class="hd">{logo}クチコミおまかせ｜お店のホームページ制作</div>{f"<div class=pg>{pg}</div>" if pg else ""}<div class="in">{body}</div></div>'
CTA='<div class="cta"><b>お申し込みはプロフィールのリンクから（1分）</b><span>DMで「モニター希望」と送るだけでもOK</span></div>'
MON='''<div class="box"><p>料金表では<b>買い切り22万円</b>の<br>「HPプレミアム」が<b>無料</b></p></div>
<ul class="chk"><li>月額なし</li><li>条件は、事例としてご紹介させていただくことだけ</li><li>先着10店・<span class="g">残り7店</span></li></ul>'''
slides=[]
# ── 事例 ──
slides.append(S('hl_jirei_01',f'''<span class="tag">制作事例</span>
<h1 class="serif">無料モニターで<br><span class="g">作ったホームページ</span></h1>
<p class="note" style="font-size:38px">実際に納品し、いま公開中の3件です。</p>
<div class="list"><div class="w">光建装さま（熊本の外壁・屋根塗装）</div><div class="w">沖田 慧さま（広告・CMのスタイリスト）</div><div class="w">2meさま（京都・祇園のネイルサロン）</div></div>
{MON}''','1 / 4'))
def case(id,pg,tag,name,img,cap,url,extra=''):
    return S(id,f'''<span class="tag">{tag}</span>
<h2 class="serif">{name}</h2>
<img class="shot" src="{F(img)}">
<p class="cap">{cap}</p><p class="url">▶ {url}</p>{extra}''',pg)
slides.append(case('hl_jirei_02','2 / 4','事例 1','光建装さま','c_hikari.jpg','熊本市東区の外壁・屋根塗装店。<br>実際の施工前・施工後の写真を大きく並べ、仕上がりの差がひと目で伝わる作りに。','hikari-kensou.pages.dev'))
slides.append(case('hl_jirei_03','3 / 4','事例 2','沖田 慧さま','c_okita.jpg','広告・CMのスタイリスト。<br>最初の画面で代表作8本の映像が3秒ごとに切り替わり、どんな仕事をする人かがすぐ伝わる作りに。','okita-stylist.pages.dev'))
slides.append(case('hl_jirei_04','4 / 4','事例 3','2meさま','c_2me.jpg','京都・祇園の古民家のネイルサロン。<br>縦書きの言葉と店先の写真で、古民家の空気を伝える作りに。','2me-nail.pages.dev',CTA))
# ── 見本 ──
slides.append(S('hl_mihon_01',f'''<span class="tag">業種別の見本</span>
<h1 class="serif">あなたの業種の<br><span class="g">見本があります</span></h1>
<p class="lead">7つの業種ごとに、シンプル・スタンダード・プレミアムの3段階の見本を用意しています。</p>
<div class="list"><div>カフェ</div><div>ケーキ・パティスリー</div><div>飲食店</div><div>ネイルサロン</div><div>美容室</div><div>エステサロン</div><div class="w">教室・習いごと</div></div>
<p class="note">※見本のお店の名前は架空です。</p>''','1 / 4'))
def phones(items):
    return '<div class="phones">'+''.join(f'<div class="ph"><img src="{F("shots/"+k+".jpg")}"><p>{n}</p></div>' for k,n in items)+'</div>'
slides.append(S('hl_mihon_02',f'''<span class="tag">プレミアムの見本</span>
<h2 class="serif">お店の「看板」が<br>最初の画面で伝わる</h2>
{phones([("cafe","カフェ"),("pat","ケーキ・パティスリー"),("aurore","飲食店"),("nail","ネイルサロン")])}''','2 / 4'))
slides.append(S('hl_mihon_03',f'''<span class="tag">プレミアムの見本</span>
<h2 class="serif">予約・体験の入口も<br>迷わない位置に</h2>
{phones([("salon","美容室"),("esthe","エステサロン"),("kyo","教室・習いごと")])}''','3 / 4'))
slides.append(S('hl_mihon_04',f'''<span class="tag">見本を見たい方へ</span>
<h1 class="serif">自分の業種の<br><span class="g">見本を見てみる</span></h1>
<p class="lead">見本はプロフィールのリンクの「業種別の見本」から、いつでも見られます。</p>
{MON}
{CTA}''','4 / 4'))
# ── 料金 ──
slides.append(S('hl_ryokin_01',f'''<span class="tag">料金（月額）</span>
<h1 class="serif">ホームページの<br><span class="g">月額プラン</span></h1>
<div class="plans">
<div class="pl"><div class="n">HPシンプル<small>初期費用 11,000円</small></div><div class="v">5,500<span>円/月</span></div></div>
<div class="pl"><div class="n">HPスタンダード<small>初期費用 0円</small></div><div class="v">9,800<span>円/月</span></div></div>
<div class="pl hi"><div class="n">HPプレミアム<small>初期費用 0円</small></div><div class="v">19,800<span>円/月</span></div></div>
</div>
<p class="note">表示価格はすべて税込です。月額プランの最低契約期間は3か月。そのあとはいつでも解約できます（次の請求日の前日で終了・日割りの返金はありません）。</p>''','1 / 3'))
slides.append(S('hl_ryokin_02',f'''<span class="tag">料金（買い切り）</span>
<h1 class="serif">制作だけなら<br><span class="g">買い切り</span></h1>
<div class="plans">
<div class="pl"><div class="n">HPシンプル</div><div class="v">66,000<span>円</span></div></div>
<div class="pl"><div class="n">HPスタンダード</div><div class="v">118,000<span>円</span></div></div>
<div class="pl hi"><div class="n">HPプレミアム</div><div class="v">220,000<span>円</span></div></div>
</div>
<p class="note">表示価格はすべて税込です。買い切りは制作のみで、更新・運用は含みません。独自ドメイン（.comなど）は1年目から年額の実費がかかります。</p>''','2 / 3'))
slides.append(S('hl_ryokin_03',f'''<span class="tag">年末無料モニター</span>
<h1 class="serif">いまなら<br><span class="g">0円で作れます</span></h1>
<div class="vs"><div class="c"><small>料金表（買い切り）</small><b>22万円</b><em>HPプレミアム</em></div><div class="ar">→</div><div class="c m"><small>無料モニター</small><b>0円</b><em>月額なし</em></div></div>
<ul class="chk"><li>条件は、事例としてご紹介させていただくことだけ</li><li>先着10店・<span class="g">残り7店</span></li></ul>
{CTA}''','3 / 3'))
# ── よくある質問 ──
def qa(q,a,sub=''):
    return f'<div class="qa"><div class="q"><i>Q</i><span>{q}</span></div><div class="a"><i>A</i><span>{a}{f"<small>{sub}</small>" if sub else ""}</span></div></div>'
slides.append(S('hl_faq_01',f'''<span class="tag">よくある質問</span>
{qa("どうやって申し込むの？","プロフィールのリンクから1分で申し込めます。DMで「モニター希望」と送るだけでもOKです。")}
<div class="sep"></div>
{qa("本当に0円？ 月額は？","料金表では買い切り22万円の<span class=nw>「HPプレミアム」</span>を、完成版まで無料で制作します。月額はかかりません。","※独自ドメイン（.comなど）を使う場合は、年額の実費がかかります。")}''','1 / 4'))
slides.append(S('hl_faq_02',f'''<span class="tag">よくある質問</span>
{qa("条件はありますか？","完成したホームページを、当方のSNSや制作実績で事例としてご紹介させていただくことだけです。")}
<div class="sep"></div>
{qa("どれくらいで見られる？","お申し込みのあと、見本を3営業日ほどでお届けします。","完成版までの期間は、内容を伺ってからご案内します。")}''','2 / 4'))
slides.append(S('hl_faq_03',f'''<span class="tag">よくある質問</span>
{qa("解約はどうなりますか？","無料モニターは月額がないので、毎月のお支払いはありません。","月額プランをお選びの場合は最低3か月。そのあとはいつでも解約できます（次の請求日の前日で終了・日割りの返金はありません）。")}
<div class="sep"></div>
{qa("パソコンが苦手でも大丈夫？","大丈夫です。やりとりはLINEかメールだけ。お店の作業は、写真や情報を送る・確認する・公開のOKを出す、の3つです。","営業の電話はしません。")}''','3 / 4'))
slides.append(S('hl_faq_04',f'''<span class="tag">お申し込み</span>
<h1 class="serif">年末無料モニター<br><span class="g">残り7店</span></h1>
{MON}
<p class="lead">無料モニターは今回限りです。</p>
{CTA}''','4 / 4'))
html=f'<html><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(slides)}</body></html>'
open(f'{D}/slides.html','w').write(html)
import re
ids=re.findall(r'class="s" id="([^"]+)"',html)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':2000})
    pg.goto(f'file://{D}/slides.html');pg.wait_for_timeout(1200)
    bad=pg.evaluate("""[...document.querySelectorAll('.s')].flatMap(s=>{const o=s.getBoundingClientRect();return [...s.querySelectorAll('.in *, .hd, .pg')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.top<o.top+240||r.bottom>o.bottom-260||r.left<o.left+80||r.right>o.right-80)&&!e.closest('.hd')&&!e.classList.contains('pg')}).map(e=>s.id+':'+e.tagName+':'+(e.textContent||'').trim().slice(0,14)+':'+Math.round(e.getBoundingClientRect().bottom-o.top))})""")
    print('safe-area NG:',bad[:20])
    ov=pg.evaluate("""[...document.querySelectorAll('.s .in')].filter(e=>e.scrollHeight>e.clientHeight+1).map(e=>e.parentElement.id+':'+e.scrollHeight+'/'+e.clientHeight)""")
    print('overflow:',ov)
    import os; os.makedirs(f'{D}/out',exist_ok=True)
    for i in ids: pg.locator('#'+i).screenshot(path=f'{D}/out/{i}.jpg',type='jpeg',quality=92)
    b.close()
print(len(ids),ids)
