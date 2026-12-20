import sys
T={
 'okita':dict(bg='#3A3B3E',bg2='#2C2D30',acc='#E4E4E0',acc_ink='#1F2022',ink='#FFFFFF',note='#D4D5D8',brand='#B9BABE',name='沖田 慧',ind='広告・CMのスタイリスト',url='okita-stylist.pages.dev',left='8'),
 'tume':dict(bg='#43302A',bg2='#33241F',acc='#E6C7A5',acc_ink='#2A1C16',ink='#FFF8F0',note='#E9DCCD',brand='#CDB9A6',name='2me',ind='京都・祇園のネイルサロン',url='2me-nail.pages.dev',left='7'),
}
CSS='''*{box-sizing:border-box;margin:0;padding:0}
body{font-family:"Noto Sans CJK JP",sans-serif;background:#999}
.o{width:1080px;height:1350px;position:relative;overflow:hidden;background:var(--bg);color:var(--ink);margin-bottom:20px}
.top{position:absolute;left:72px;right:72px;top:72px}
.tag{display:inline-block;background:var(--acc);color:var(--acc-ink);font-weight:900;font-size:34px;padding:8px 26px;border-radius:6px;letter-spacing:.04em}
h2{font-size:72px;font-weight:900;line-height:1.2;margin-top:20px}
.brand{position:absolute;left:72px;bottom:44px;font-size:30px;font-weight:700;color:var(--brand);display:flex;align-items:center;gap:14px}
.brand i{font-style:normal;background:var(--ink);color:var(--bg);width:50px;height:50px;border-radius:8px;display:grid;place-items:center;font-weight:900;font-size:30px}
.note{position:absolute;left:72px;right:72px;font-size:40px;font-weight:700;line-height:1.45;color:var(--note)}
.bar{height:40px;background:#eceae7;display:flex;align-items:center;gap:10px;padding:0 18px}
.bar b{width:13px;height:13px;border-radius:50%;background:#c6c3bf;display:block}
.bar span{margin-left:14px;font-size:21px;color:#5f5c58}
.ph{position:absolute;border-radius:40px;overflow:hidden;border:10px solid #111;background:#111;box-shadow:0 30px 60px rgba(0,0,0,.45)}
.ph img{display:block;width:100%}
.swipe{position:absolute;right:72px;bottom:36px;display:flex;align-items:center;gap:14px;font-size:32px;font-weight:700;color:var(--brand)}
.swipe i{font-style:normal;width:64px;height:64px;border-radius:50%;background:var(--acc);color:var(--acc-ink);display:grid;place-items:center;font-size:46px;font-weight:900;padding-bottom:6px}
.c1 h1{font-size:104px;font-weight:900;line-height:1.05;margin:18px 0 10px}
.c1 h1 small{font-size:56px;margin-left:8px}
.c1 .ind{display:inline-block;background:var(--acc);color:var(--acc-ink);font-weight:900;font-size:42px;padding:4px 18px;border-radius:6px}
.shot{position:absolute;left:40px;top:420px;width:960px;border-radius:14px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.5);background:#fff}
.shot img{display:block;width:100%}
.c1 .ph{top:600px;width:290px;right:40px}
.c1 .live{position:absolute;left:72px;top:1150px;font-size:40px;font-weight:900;line-height:1.35}
.grid{position:absolute;left:40px;right:40px;top:350px;display:grid;grid-template-columns:1fr 1fr;gap:16px}
.cell{position:relative;height:var(--ch,208px);border-radius:10px;overflow:hidden;background:#fff}
.cell img{width:100%;height:100%;object-fit:cover;object-position:top;display:block}
.cell p{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(transparent,var(--bg2) 55%);padding:44px 16px 10px;font-size:34px;font-weight:900;white-space:nowrap;color:#fff}
.cell p b{color:var(--acc);margin-right:10px}
.tabs{position:absolute;left:40px;right:40px;top:350px;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.tb{background:var(--bg2);border-radius:12px;overflow:hidden}
.tb img{display:block;width:100%;height:300px;object-fit:cover;object-position:var(--op,top)}
.tb span{display:block;font-size:38px;font-weight:900;padding:12px 20px;color:var(--ink)}
.pc{position:absolute;left:40px;top:360px;width:740px;border-radius:14px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.5);background:#fff}
.pc img{display:block;width:100%;height:auto;max-height:640px;object-fit:cover;object-position:top}
.c1d .ph{top:340px;width:340px;right:40px}
.lshot{position:absolute;top:340px;left:40px;right:40px;border-radius:14px;overflow:hidden;box-shadow:0 24px 50px -20px rgba(0,0,0,.5);background:#fff}
.lshot img{display:block;width:100%;height:auto;object-fit:cover;object-position:top}
.phones{position:absolute;top:340px;left:30px;right:30px;display:flex;justify-content:space-between}
.phones .ph{position:static;width:326px;height:705px}
.phones .ph img{max-height:100%;object-fit:cover;object-position:top}
.c2d .ph{left:72px;top:340px;width:390px}
.steps{position:absolute;left:500px;right:72px;top:360px;display:flex;flex-direction:column;gap:26px}
.st{background:#fff;border-left:14px solid var(--bg);border-radius:12px;padding:30px 28px;color:var(--bg2)}
.st b{display:block;font-size:52px;font-weight:900}
.st span{display:block;font-size:32px;color:#555;margin-top:10px;line-height:1.4;font-weight:700}
.st.a2{border-left-color:var(--acc)}
.c3 .in{position:absolute;left:72px;right:72px;top:72px}
.c3 .nums{display:flex;gap:22px;margin-top:44px}
.c3 .num{flex:1;background:var(--ink);color:var(--bg2);border-radius:16px;padding:20px 14px;text-align:center}
.c3 .num small{display:block;font-size:38px;font-weight:700;opacity:.75}
.c3 .num b{display:block;font-size:88px;font-weight:900;line-height:1.1}
.c3 .num.y{background:var(--acc);color:var(--acc-ink)}
.c3 .only{margin-top:36px;border-top:2px solid var(--acc);border-bottom:2px solid var(--acc);padding:18px 0;font-size:52px;font-weight:900;text-align:center;letter-spacing:.04em}
.c3 .only span{color:var(--acc)}
.c3 .cond{font-size:34px;font-weight:700;color:var(--note);margin-top:28px;line-height:1.5}
.c3 .cta{margin-top:30px;display:inline-block;white-space:nowrap;background:var(--acc);color:var(--acc-ink);font-size:50px;font-weight:900;padding:16px 46px;border-radius:999px;letter-spacing:.06em}
.c3 .cta2{display:inline-block;margin-left:22px;font-size:32px;font-weight:900;color:var(--ink);vertical-align:middle;margin-top:30px}
.c3 .ex{position:absolute;left:72px;right:72px;bottom:44px;height:210px;border-radius:14px;overflow:hidden;background:#fff}
.c3 .ex img{width:100%;height:100%;object-fit:cover;object-position:top}
.c3 .ex span{position:absolute;left:0;top:0;background:var(--acc);color:var(--acc-ink);font-weight:900;font-size:28px;padding:6px 16px;border-bottom-right-radius:10px}
'''
BR='<div class="brand"><i>ク</i>クチコミおまかせ｜ホームページ制作</div>'
SW='<div class="swipe"><i>›</i>スワイプ</div>'
def page(k,slides):
    t=T[k]
    v=f":root{{--bg:{t['bg']};--bg2:{t['bg2']};--acc:{t['acc']};--acc-ink:{t['acc_ink']};--ink:{t['ink']};--note:{t['note']};--brand:{t['brand']}}}"
    return f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><style>{v}{CSS}</style></head><body>'+''.join(slides)+'</body></html>'
def cover(k,pc,sp):
    t=T[k]
    return f'''<div class="o c1" id="s1"><div class="top"><span class="tag">制作実績</span><h1>{t['name']}<small>さま</small></h1><p class="ind">{t['ind']}</p></div>
<div class="shot"><div class="bar"><b></b><b></b><b></b><span>{t['url']}</span></div><img src="{pc}"></div><div class="ph"><img src="{sp}"></div>
<p class="live">実際に納品し、<br>公開中のホームページです</p>{SW}{BR}</div>'''
def grid(id,tag,h,cells,ch=208,note=''):
    c=''.join(f'<div class="cell"><img src="{s}" style="object-position:{op}"><p><b>{i+1}</b>{n}</p></div>' for i,(s,n,op) in enumerate(cells))
    nt=f'<p class="note" style="top:1150px">{note}</p>' if note else ''
    return f'<div class="o" id="{id}" style="--ch:{ch}px"><div class="top"><span class="tag">{tag}</span><h2>{h}</h2></div><div class="grid">{c}</div>{nt}{BR}</div>'
def tabs(id,tag,h,items,note,ih=300):
    c=''.join(f'<div class="tb"><img src="{s}" style="height:{ih}px;object-position:{op}"><span>{n}</span></div>' for s,n,op in items)
    return f'<div class="o" id="{id}"><div class="top"><span class="tag">{tag}</span><h2>{h}</h2></div><div class="tabs">{c}</div><p class="note" style="top:1160px">{note}</p>{BR}</div>'
def pcsp(id,tag,h,pc,sp,note,op='top'):
    return f'<div class="o c1d" id="{id}"><div class="top"><span class="tag">{tag}</span><h2>{h}</h2></div><div class="pc"><div class="bar"><b></b><b></b><b></b><span>パソコン</span></div><img src="{pc}" style="object-position:{op}"></div><div class="ph"><img src="{sp}"></div><p class="note" style="top:1100px;right:440px">{note}</p>{BR}</div>'
def lshot(id,tag,h,img,label,note,hgt=700,op='top',sw=False,nt=1150):
    return f'<div class="o" id="{id}"><div class="top"><span class="tag">{tag}</span><h2>{h}</h2></div><div class="lshot"><div class="bar"><b></b><b></b><b></b><span>{label}</span></div><img src="{img}" style="max-height:{hgt}px;object-position:{op}"></div><p class="note" style="top:{nt}px">{note}</p>{SW if sw else ""}{BR}</div>'
def phones(id,tag,h,imgs,note):
    c=''.join(f'<div class="ph"><img src="{s}"></div>' for s in imgs)
    return f'<div class="o" id="{id}"><div class="top"><span class="tag">{tag}</span><h2>{h}</h2></div><div class="phones">{c}</div><p class="note" style="top:1100px">{note}</p>{BR}</div>'
def contact(id,tag,h,sp,steps):
    c=''.join(f'<div class="st{" a2" if i%2 else ""}"><b>{b}</b><span>{s}</span></div>' for i,(b,s) in enumerate(steps))
    return f'<div class="o c2d" id="{id}"><div class="top"><span class="tag">{tag}</span><h2>{h}</h2></div><div class="ph"><img src="{sp}"></div><div class="steps">{c}</div>{BR}</div>'
def monitor(k,ex):
    t=T[k]
    return f'''<div class="o c3" id="s9"><div class="in"><span class="tag">年末無料モニター</span><h2>あなたのお店の<br>ホームページも、<br>完成版まで無料で。</h2>
<div class="nums"><div class="num"><small>先着</small><b>10店</b></div><div class="num y"><small>残り</small><b>{t['left']}店</b></div><div class="num"><small>完成版まで</small><b>無料</b></div></div>
<p class="only">無料モニターは、<span>今回限り</span>です。</p>
<p class="cond">料金表では22万円のプランを無料で制作。<br>条件は、制作実績としてご紹介させていただくことだけ。</p>
<span class="cta">お早めに</span><span class="cta2">お申し込みはプロフィールのリンクから</span></div>
<div class="ex"><img src="{ex}"><span>制作例：{t['name']}さま</span></div></div>'''

def tabs1(id,tag,h,items,note,ih=330):
    return tabs(id,tag,h,items,note,ih).replace('<div class="tabs">','<div class="tabs" style="grid-template-columns:1fr;gap:16px">').replace('<span>','<span style="padding:8px 20px">')
