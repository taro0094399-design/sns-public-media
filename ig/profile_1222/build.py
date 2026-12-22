#!/usr/bin/env python3
# Instagramプロフィール整備 12/22：固定投稿③（無料モニター＋無料診断）2枚、ハイライト表紙4つ、沖田さま③の残り数の差し替え
import sys
from playwright.sync_api import sync_playwright
D='/home/claude/ig1222'
GOLD='#CBA65C'; BK='#0B0B0B'
css=f'''
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:"Noto Sans CJK JP",sans-serif;background:#777}}
.s{{position:relative;overflow:hidden;background:{BK};color:#fff;margin:20px}}
.p{{width:1080px;height:1350px}}
.frame{{position:absolute;inset:36px;border:2px solid rgba(203,166,92,.38)}}
.serif{{font-family:"Noto Serif CJK JP",serif;font-weight:900}}
.g{{color:{GOLD}}}
.tag{{display:inline-block;border:2px solid {GOLD};color:{GOLD};font-size:34px;font-weight:700;padding:6px 22px;letter-spacing:.08em}}
.foot{{position:absolute;left:0;right:0;bottom:62px;text-align:center;font-size:30px;font-weight:700;color:#bfb7a6;display:flex;justify-content:center;align-items:center;gap:14px}}
.foot img{{width:40px;height:40px;background:#fff;border-radius:8px;padding:4px}}
.swipe{{position:absolute;right:84px;bottom:66px;font-size:30px;font-weight:700;color:{GOLD};display:flex;align-items:center;gap:10px}}
.swipe i{{display:inline-flex;width:44px;height:44px;border-radius:50%;background:{GOLD};color:{BK};font-style:normal;align-items:center;justify-content:center;font-weight:900}}
/* 1枚目 */
#m1 .in{{position:absolute;left:96px;right:96px;top:100px}}
#m1 h1{{font-size:104px;line-height:1.18;margin-top:28px;white-space:nowrap}}
#m1 .lead{{font-size:40px;font-weight:900;line-height:1.5;margin-top:26px}}
#m1 .row{{display:flex;align-items:center;gap:40px;margin-top:34px}}
#m1 .circ{{width:250px;height:250px;border:6px solid {GOLD};border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;color:{GOLD}}}
#m1 .circ small{{font-size:40px;font-weight:900}}
#m1 .circ b{{font-size:108px;font-weight:900;line-height:1}}
#m1 .circ b span{{font-size:64px}}
#m1 .circ em{{font-style:normal;font-size:24px;font-weight:700;margin-top:0}}
#m1 .zero{{font-size:210px;font-weight:900;color:{GOLD};line-height:1}}
#m1 .zero span{{font-size:100px}}
#m1 .hr{{height:2px;background:{GOLD};margin:34px 0 0}}
#m1 .cond{{font-size:34px;font-weight:700;color:#d9d2c3;line-height:1.6}}
#m1 .how{{margin-top:30px;display:flex;gap:18px}}
#m1 .how div{{flex:1;background:#1c1a16;border:2px solid rgba(203,166,92,.55);border-radius:14px;padding:18px 22px;font-size:32px;font-weight:700;line-height:1.45}}
#m1 .how div b{{display:block;color:{GOLD};font-size:28px;margin-bottom:4px}}
#m1 .last{{font-size:52px;text-align:center;margin-top:48px}}
/* 2枚目 */
#m2 .in{{position:absolute;left:96px;right:96px;top:100px}}
#m2 h2{{font-size:84px;line-height:1.22;margin-top:28px;white-space:nowrap}}
#m2 .lead{{font-size:40px;font-weight:700;line-height:1.55;margin-top:30px;color:#e9e3d6}}
#m2 .stats{{display:flex;gap:20px;margin-top:36px}}
#m2 .st{{flex:1;border:3px solid {GOLD};border-radius:16px;text-align:center;padding:22px 8px}}
#m2 .st small{{display:block;font-size:30px;font-weight:700;color:#cfc7b6}}
#m2 .st b{{display:block;font-size:84px;font-weight:900;color:{GOLD};line-height:1.15}}
#m2 .st b span{{font-size:40px}}
#m2 ul{{list-style:none;margin-top:34px}}
#m2 li{{font-size:38px;font-weight:700;line-height:1.5;padding-left:52px;position:relative;margin-bottom:16px}}
#m2 li:before{{content:"";position:absolute;left:0;top:14px;width:30px;height:30px;border-radius:50%;background:{GOLD}}}
#m2 .btn{{display:inline-block;margin-top:18px;background:{GOLD};color:{BK};font-size:42px;font-weight:900;padding:22px 46px;border-radius:999px}}
/* ハイライト表紙 1080×1920、中央の円の中に収める */
.h{{width:1080px;height:1920px;display:flex;align-items:center;justify-content:center}}
.h .ring{{width:760px;height:760px;border-radius:50%;border:5px solid {GOLD};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px}}
.h svg{{width:300px;height:300px}}
.h p{{white-space:nowrap;font-size:96px;font-weight:900;color:{GOLD};letter-spacing:.06em}}
/* 残り数の箱（沖田さま③の差し替え用） */
#nb{{width:297.33px;height:192px;margin:20px;background:#E4E4E0;color:#1F2022;border-radius:16px;padding:20px 14px;text-align:center;font-family:"Noto Sans CJK JP"}}
#nb small{{display:block;font-size:38px;font-weight:700;opacity:.75}}
#nb b{{display:block;font-size:88px;font-weight:900;line-height:1.1}}
'''
logo=f'<img src="file://{D}/logo.png">'
foot=f'<div class="foot">{logo}クチコミおまかせ｜お店のホームページ制作</div>'
m1=f'''<div class="s p" id="m1"><div class="frame"></div><div class="in">
<span class="tag">年末無料モニター</span>
<h1 class="serif">ホームページを、<br><span class="g">完成版まで0円。</span></h1>
<p class="lead">料金表では<span class="g">22万円</span>の「HPプレミアム」を、<br>無料で制作・公開します。</p>
<div class="row"><div class="circ"><small>残り</small><b>7<span>店</span></b><em>先着10店</em></div>
<p class="cond" style="flex:1">条件は、完成した<br>ホームページを制作実績として<br>ご紹介させていただくことだけ。</p></div>
<div class="hr"></div>
<div class="how"><div><b>申し込み</b>プロフィールの<br>リンクから1分</div><div><b>DMでも</b>「モニター希望」<br>と送るだけ</div></div>
<p class="last serif">無料モニターは、<span class="g">今回限りです。</span></p>
</div><div class="swipe">無料診断も<i>›</i></div></div>'''
ic_case='<svg viewBox="0 0 100 100" fill="none" stroke="'+GOLD+'" stroke-width="6" stroke-linejoin="round"><rect x="10" y="18" width="80" height="58" rx="6"/><path d="M10 32h80"/><path d="M32 86h36M50 76v10"/><path d="M36 55l10 9 20-20" stroke-linecap="round"/></svg>'
ic_mihon='<svg viewBox="0 0 100 100" fill="none" stroke="'+GOLD+'" stroke-width="6" stroke-linejoin="round"><rect x="8" y="14" width="84" height="72" rx="6"/><path d="M8 30h84"/><circle cx="18" cy="22" r="2" fill="'+GOLD+'"/><circle cx="27" cy="22" r="2" fill="'+GOLD+'"/><rect x="20" y="42" width="28" height="32"/><path d="M58 44h22M58 56h22M58 68h14"/></svg>'
ic_price='<svg viewBox="0 0 100 100" fill="none" stroke="'+GOLD+'" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><circle cx="50" cy="50" r="40"/><path d="M34 28l16 22 16-22M50 50v26M36 54h28M36 66h28"/></svg>'
ic_faq='<svg viewBox="0 0 100 100" fill="none" stroke="'+GOLD+'" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><path d="M14 16h72a6 6 0 0 1 6 6v44a6 6 0 0 1-6 6H44L26 88V72H14a6 6 0 0 1-6-6V22a6 6 0 0 1 6-6z"/><path d="M40 36a10 10 0 1 1 14 9c-3 1.5-4 3-4 6v2"/><circle cx="50" cy="61" r="1.5" fill="'+GOLD+'"/></svg>'
def hl(id,ic,t): return f'<div class="s h" id="{id}"><div class="ring">{ic}<p style="font-size:{96 if len(t)<4 else 76}px">{t}</p></div></div>'
m2=f'''<div class="s p" id="m2"><div class="frame"></div><div class="in">
<span class="tag">無料・1分</span>
<h2 class="serif">お店のGoogleマップ、<br><span class="g">何点ですか？</span></h2>
<p class="lead">「Googleマップ運用レベル診断」。<br>8つの質問にタップで答えるだけで、<br>その場で点数とレベルが分かります。</p>
<div class="stats"><div class="st"><small>質問</small><b>8<span>問</span></b></div><div class="st"><small>かかる時間</small><b>1<span>分</span></b></div><div class="st"><small>満点</small><b>125<span>点</span></b></div></div>
<ul><li>12項目の結果つき</li><li>料金はかかりません</li></ul>
<span class="btn">診断はプロフィールのリンクから</span>
</div>{foot}</div>'''
html=f'<html><head><meta charset="utf-8"><style>{css}</style></head><body>{m1}{m2}{hl("h1",ic_case,"事例")}{hl("h2",ic_mihon,"見本")}{hl("h3",ic_price,"料金")}{hl("h4",ic_faq,"よくある質問")}<div id="nb"><small>残り</small><b>7店</b></div></body></html>'
open(f'{D}/slides.html','w').write(html)
names={'m1':'pin_monitor_1','m2':'pin_monitor_2','h1':'hl_jirei','h2':'hl_mihon','h3':'hl_ryokin','h4':'hl_faq','nb':'nb7'}
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1400})
    pg.goto(f'file://{D}/slides.html');pg.wait_for_timeout(800)
    for k,v in names.items():
        el=pg.locator('#'+k);el.screenshot(path=f'{D}/out/{v}.png' if k=='nb' else f'{D}/out/{v}.jpg',**({} if k=='nb' else {'type':'jpeg','quality':92}))
    print(pg.evaluate("[...document.querySelectorAll('.s *')].filter(e=>{const r=e.getBoundingClientRect(),o=e.closest('.s').getBoundingClientRect();return r.right>o.right-36||r.bottom>o.bottom-36}).filter(e=>!e.classList.contains('frame')).map(e=>e.closest('.s').id+':'+e.tagName+':'+e.textContent.slice(0,12)).slice(0,12)"))
    b.close()
