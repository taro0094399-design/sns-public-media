/* お店ごとの見本：共通スクリプト（12/7）
   ?d=<id> で GitHub の公開データ（店名・住所・電話・評価など、公開情報のみ）を読み、[data-f] に差し込む。
   データがない・読めないときは、ページ内の既定値（見本）のまま表示する。 */
(function(){
  var q=new URLSearchParams(location.search), id=(q.get('d')||'').replace(/[^a-z0-9_-]/gi,'');
  var DATA='https://raw.githubusercontent.com/taro0094399-design/sns-public-media/main/mihon-data/';
  var APPLY='https://kuchikomi-hp.com/';
  var mo=new Date().getMonth()+1;
  function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function set(f,v,html){document.querySelectorAll('[data-f="'+f+'"]').forEach(function(el){if(html)el.innerHTML=v;else el.textContent=v})}
  function stars(r){var n=Math.round(r*2)/2,s='';for(var i=1;i<=5;i++)s+=i<=n?'★':(i-.5===n?'★':'☆');return s}
  // 季節の一言（ページ側で data-season の候補を持つ）
  document.querySelectorAll('[data-season]').forEach(function(el){
    try{var m=JSON.parse(el.getAttribute('data-season'));var k=Object.keys(m).find(function(k){return k.split(',').map(Number).indexOf(mo)>=0});if(k)el.textContent=m[k];else el.remove()}catch(e){}
  });

  // 日本語の改行を文節で（Safari は word-break:auto-phrase 非対応のため、助詞・句読点の後ろでだけ折り返す）
  function jaPhrase(root){
    var SEL='h1,h2,h3,h4,h5,p,li,dd,dt,figcaption,blockquote,summary,td,th,.btn,button,label,.k,em,b,small,span:not(.jp)';
    var re=/(?=[（「『])|(?<=[、。！？」』）・：／])|(?<=[をにはがでともへや](?=[^ぁ-んゃゅょっー、。！？」』）・]))|(?<=[^そこあどん]の)(?=[^でにだはもかのがをゃゅょっー、。！？」』）])|(?<=[ぁ-ん])(?<![おご])(?=[一-龯々])/;
    (root||document).querySelectorAll(SEL).forEach(function(el){
      if(el.closest('[data-nophr],[aria-hidden=true],script,style,.mihon-bar summary i'))return;var cs=getComputedStyle(el),ds=cs.display;if(cs.whiteSpace.indexOf('nowrap')>=0||(el.parentElement&&getComputedStyle(el.parentElement).whiteSpace.indexOf('nowrap')>=0))return;var bf=getComputedStyle(el,'::before').content,af=getComputedStyle(el,'::after').content;if((bf&&bf!=='none'&&bf!=='normal')||(af&&af!=='none'&&af!=='normal'))return;if(ds.indexOf('flex')>=0||ds.indexOf('grid')>=0)return;
      [].slice.call(el.childNodes).forEach(function(n){
        if(n.nodeType!==3)return;var t=n.nodeValue;if(t.replace(/\s/g,'').length<7||!/[ぁ-ん]/.test(t))return;
        var parts=t.split(re);if(parts.length<2)return;
        var f=document.createDocumentFragment();parts.forEach(function(p){if(!p)return;if(p.length>14){f.appendChild(document.createTextNode(p));return}var sp=document.createElement('span');sp.className='jp';sp.textContent=p;f.appendChild(sp)});
        n.parentNode.replaceChild(f,n);
      });
    });
  }
  window.jaPhrase=jaPhrase;
  // 12/8 HP箱：店のデータがない欄は、仮の値を出さずに隠す（仮の評価・営業時間・電話が本物に見えないように）
  function hideEl(e){if(e){e.hidden=true;e.style.setProperty('display','none','important');e.setAttribute('data-mh-hidden','')}}
  var LABEL=/(?:[／\/、]\s*)?(?:Googleの口コミ(?:の評価)?(?:は)?|受付時間|受付|レッスン日|営業時間|お電話|電話)\s*[：:]?\s*$/;
  var GRP={rating:['rating','reviews','stars'],reviews:['rating','reviews','stars'],hours:['hours'],phone:['phone']};
  var STOP='section,main,footer,header,body,form,ul,ol,dl,table,nav,[data-page]';
  function extra(q,p){return (q.textContent||'').replace(/\s+/g,'').length-(p.textContent||'').replace(/\s+/g,'').length}
  function prune(f){
    var g=GRP[f]||[f];
    document.querySelectorAll('[data-opt]').forEach(function(e){if(e.getAttribute('data-opt').split(/\s+/).some(function(x){return g.indexOf(x)>=0}))hideEl(e)});
    if(f==='phone')document.querySelectorAll('a[data-tel]').forEach(hideEl);
    g.forEach(function(k){document.querySelectorAll('[data-f="'+k+'"]').forEach(function(el){
      if(el.closest('[data-mh-hidden]'))return;
      var p=el,last=null;
      while(p.parentElement&&!p.parentElement.matches(STOP)){var q=p.parentElement;
        var other=[].slice.call(q.querySelectorAll('[data-f]')).some(function(x){return g.indexOf(x.getAttribute('data-f'))<0});
        if(other||extra(q,p)>16)break;last=q;p=q}
      if(last){hideEl(last);var ps=last.previousElementSibling;if(ps&&ps.matches('dt,.lb'))hideEl(ps);return}
      var pv=el.previousSibling,nx=el.nextSibling;
      if(pv&&pv.nodeType===3)pv.nodeValue=pv.nodeValue.replace(LABEL,'');
      if(nx&&nx.nodeType===3)nx.nodeValue=nx.nodeValue.replace(/^\s*[／\/。、]\s*/,'');
      var pe=el.previousElementSibling;if(pe&&pe.matches('dt,.lb'))hideEl(pe);
      hideEl(el)})});
  }
  function initial(name){var n=(name||'').replace(/^(学習塾|個別指導|進学塾|英会話|ピアノ教室|音楽教室|パティスリー|洋菓子店|洋菓子|ケーキハウス|ケーキの店|ケーキ工房|ケーキ屋|ケーキ)\s*/,'').replace(/^[\s「『【（(〔\[]+/,'');var c=Array.from(n)[0]||'';return /[a-z]/.test(c)?c.toUpperCase():c}
  function fmtRating(el,r){var t=(el.getAttribute('data-def')!=null?el.getAttribute('data-def'):el.textContent);return (/^\s*★/.test(t)?'★':'')+Number(r).toFixed(1)}
  function apply(d){
    var name=d.name||'';
    document.querySelectorAll('[data-f="rating"]').forEach(function(e){if(e.getAttribute('data-def')==null)e.setAttribute('data-def',e.textContent)});
    if(name){var nl=Array.from(name).length;document.documentElement.classList.toggle('mh-long',nl>12);document.documentElement.classList.toggle('mh-xlong',nl>20);set('name',name);document.title=name+'｜ホームページ見本';var ini=initial(name);if(ini)document.querySelectorAll('[data-init]').forEach(function(e){e.textContent=ini})}
    if(d.area)set('area',d.area);
    if(d.address){set('address',d.address);}
    if(d.phone){set('phone',d.phone);document.querySelectorAll('[data-tel]').forEach(function(a){a.href='tel:'+d.phone.replace(/[^0-9+]/g,'')});}
    else if(id)prune('phone');
    if(d.hours&&d.hours.length){set('hours',d.hours.map(esc).join('<br>'),true);document.querySelectorAll('[data-hours-grid]').forEach(function(g){g.innerHTML=d.hours.map(function(h){var m=String(h).match(/^(\S+?曜(?:日)?)\s*(.*)$/);var day=m?m[1].replace(/曜日?$/,''):'';var t=m?m[2]:String(h);var off=/定休|休み/.test(t);return '<div'+(off?' class="x"':'')+'><b>'+esc(day)+'</b>'+esc(off?'お休み':t)+'</div>'}).join('')});}
    else if(id)prune('hours');
    if(Number(d.rating)>0&&Number(d.reviews)>0){document.querySelectorAll('[data-f="rating"]').forEach(function(e){e.textContent=fmtRating(e,d.rating)});set('reviews',String(d.reviews));set('stars',stars(d.rating));document.querySelectorAll('[data-show="rating"]').forEach(function(e){e.hidden=false});}
    else if(id)prune('rating');
    if(d.voices&&d.voices.length){
      var box=document.querySelector('[data-f="voices"]');
      if(box){box.innerHTML=d.voices.slice(0,3).map(function(v){return '<blockquote><p>'+esc(v.text)+'</p><cite>Googleの口コミより（★'+esc(v.stars)+'）</cite></blockquote>'}).join('');}
    }
    var mq=encodeURIComponent((d.address||'')+' '+name);
    document.querySelectorAll('iframe[data-map]').forEach(function(f){if(d.address||name)f.src='https://maps.google.com/maps?q='+mq+'&z=16&output=embed'});
    if(d.maps_url)document.querySelectorAll('[data-maps]').forEach(function(a){a.href=d.maps_url});
    // 12/9 HP箱：店ごとの文・リンク・写真の差し込み（DM見本。写真はその店のInstagramの投稿だけ）
    if(d.text){Object.keys(d.text).forEach(function(k){document.querySelectorAll('[data-t="'+k+'"]').forEach(function(e){e.textContent=d.text[k]})})}
    if(d.links){Object.keys(d.links).forEach(function(k){document.querySelectorAll('[data-l="'+k+'"]').forEach(function(a){a.href=d.links[k];a.hidden=false})})}
    if(d.photos){var P=d.photos;document.querySelectorAll('img[data-ph]').forEach(function(im){var u=P[im.getAttribute('data-ph')];if(u){im.src=u;im.removeAttribute('srcset')}});document.querySelectorAll('[data-phbg]').forEach(function(e){var u=P[e.getAttribute('data-phbg')];if(u)e.style.backgroundImage='url('+u+')'});document.querySelectorAll('[data-imgnote]').forEach(function(e){e.textContent='写真はお店のInstagramの投稿からお借りしています（公開前に必ずお許しをいただきます）。'});document.documentElement.classList.add('mh-ownph')}
    var ap=APPLY+'?shop='+encodeURIComponent(name)+'&r=mihon&t=monitor#apply';
    document.querySelectorAll('[data-apply]').forEach(function(a){a.href=ap});
  }
  function reveal(){try{clearTimeout(window.__mhT)}catch(e){}document.documentElement.classList.remove('mh-wait')}
  // 見本の帯（ページ最上部）
  var bar=document.createElement('div');bar.className='mihon-bar';
  bar.innerHTML='<p><b>このページは見本です。</b><span class="mb-long">無料モニター期間中のため、お店の公開情報をもとに簡単な見本をお作りしました。ヒアリングのうえ、完成版に近い形でお作りします。</span><span class="mb-note" data-imgnote>写真はイメージです。</span></p><a data-apply href="'+APPLY+'?r=mihon&t=monitor#apply">この見本で無料モニターに申し込む</a>';
  if(!document.body.hasAttribute('data-chooser')&&!q.get('embed'))document.body.insertBefore(bar,document.body.firstChild);
  var css=document.createElement('style');css.textContent='header a:has([data-f="name"]){min-width:0;flex:0 1 auto}header [data-f="name"]{min-width:0}html.mh-long header [data-f="name"]{white-space:normal!important;overflow-wrap:anywhere;display:-webkit-box!important;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;line-height:1.25!important}@media(max-width:760px){html.mh-long header [data-f="name"]{font-size:15px!important}html.mh-xlong header [data-f="name"]{font-size:13px!important}}.jp::before,.jp::after{content:none!important;display:none!important}.jp{display:inline-block!important;width:auto!important;margin:0!important;padding:0!important;border:0!important;background:none!important;font:inherit!important;color:inherit!important;letter-spacing:inherit!important;position:static!important;transform:none!important}html,body{overflow-x:clip}header a{white-space:nowrap}.mihon-bar{background:#FFF4CC;color:#4a3b00;font:13px/1.6 system-ui,sans-serif;padding:10px 16px;display:flex;gap:10px 16px;align-items:center;justify-content:center;flex-wrap:wrap;text-align:left;position:relative;z-index:50}.mihon-bar p{margin:0;max-width:760px}.mihon-bar .mb-note{color:#7a6a2a;margin-left:4px}.mihon-bar a{background:#1B1F1D;color:#FFE38A;text-decoration:none;font-weight:700;padding:7px 14px;border-radius:4px;white-space:nowrap}@media(max-width:600px){.mihon-bar{font-size:12px;padding:8px 10px;gap:6px}.mihon-bar .mb-long{display:none}.mihon-bar>p{flex:1}.mihon-bar>a{padding:6px 10px;font-size:12px}}';
  document.head.appendChild(css);

    // プランの訴求（12/7 ユーザー：プランの差は写真の豪華さではなく、構成・メニュー・ブランディング・運用＝サービスの充実度）
  var PL1={
     simple:{nm:'HPシンプル',pr:'料金表 月5,500円（初期費用11,000円）',cp:'まずは、お店の基本をスマホで迷わず。',
      hp:['1ページで、電話・地図・営業時間・料金がすぐわかる','お店のこだわりの紹介','予約サイトへのボタン'],
      op:['サーバー・保守込み','更新 月1回まで','Googleマップの基本情報を整える（最初だけ）']},
     standard:{nm:'HPスタンダード',pr:'料金表 月9,800円（初期費用0円）',cp:'ホームページと、Googleマップの集客までおまかせ。',rec:1,
      hp:['縦長1ページで、特長・コース・流れ・口コミ・質問まで','項目へ飛べるメニュー','予約サイト・Instagram・Googleマップへのボタン','Googleの口コミ・Instagramの投稿を自動で表示','英語への切り替え'],
      op:['更新 月4回まで','Googleマップへの投稿 週1回','口コミへの返信（投稿まで代行）','月1回のレポート']},
     premium:{nm:'HPプレミアム',pr:'料金表 月19,800円（初期費用0円）',cp:'お店だけのブランドを、専属の担当のように。',
      hp:['複数ページ（コース・料金／講師／よくある質問／アクセスなど）','お店の世界観に合わせたオリジナルデザイン（ロゴ・色・書体）','動きのある演出・動画の掲載・英語への切り替え','プラン診断や予約画面など、お店に合わせた仕掛けを自由に追加'],
      op:['更新 回数無制限','Googleマップへの投稿 週2回','口コミへの返信＋低評価への個別対応','月1回のレポート＋改善のご提案','Instagram投稿文 月4本']}
    };
    var PL2={
     simple:{nm:'HPシンプル',pr:'料金表 月5,500円（初期費用11,000円）',cp:'まずは、お店の基本をスマホで迷わず。',
      hp:['1ページで、お店の基本・商品と価格・地図がすぐわかる','お電話・いまの予約先へのボタン（すべて動作確認）','スマホの下に「電話／アクセス／予約」のボタン','写真10枚まで色を整える・スマホ撮影の手引き'],
      op:['サーバー・保守込み','更新 月1回まで','Googleマップの基本情報を整える（最初だけ）']},
     standard:{nm:'HPスタンダード',pr:'料金表 月9,800円（初期費用0円）',cp:'ホームページと、Googleマップの集客までおまかせ。',rec:1,
      hp:['5〜6ページ（トップ・メニューと料金・スタッフと店内・こだわり・アクセス・予約）','予約をお店の形でサイトに組み込む（キャンセルのきまりは予約の前に）','予約ボタンの近くにGoogleの★と口コミ','写真20枚まで・店主が更新できる（または月2回まで更新代行）','Search Console・アクセス解析の設定とレポート'],
      op:['更新 月4回まで','Googleマップへの投稿 週1回','口コミへの返信（投稿まで代行）','月1回のレポート']},
     premium:{nm:'HPプレミアム',pr:'料金表 月19,800円（初期費用0円）',cp:'お店だけのブランドを、専属の担当のように。',
      hp:['8〜10ページ（スタンダードの全部＋ストーリー・コース詳細・ギャラリー・よくある質問・季節の特集・英語の要約）','お店の世界観に合わせたデザインと、ヒアリングで書く物語・撮影の指示','写真が切り替わる最初の画面などのブランドの動き（動きを減らす設定に対応）','口コミを集める仕組み・Googleビジネスプロフィールの写真と投稿の整備・毎月の改善'],
      op:['更新 回数無制限','Googleマップへの投稿 週2回','口コミへの返信＋低評価への個別対応','月1回のレポート＋改善のご提案','Instagram投稿文 月4本']}
    };
    var PL=window.MIHON_PL=(document.querySelector('meta[name=plan-rule][content="2"]')?PL2:PL1);

  // 12/8 HP箱：飲食・洋菓子（a〜）は、プランの説明を店向けの言葉に
  if(/^\/a\d/.test(location.pathname)&&PL===PL1){PL.premium.hp[0]='複数ページ（メニュー／ご予約・注文／よくある質問／お店の場所など）';PL.premium.hp[3]='サイズの目安や予約の締め切りの確認など、お店に合わせた仕掛けを自由に追加';PL.standard.hp[0]='縦長1ページで、特長・メニュー・注文の流れ・口コミ・質問まで';PL.simple.hp[2]='電話・予約サイトへのボタン'}
  // スタンダードに含まれる「英語への切り替え」と「Instagramの投稿の自動表示」（料金表どおり、12/7）
  var EN={"「弾けた！」の笑顔を、毎週の楽しみに。": "A smile of “I played it!” — every week.", "教室の3つの約束": "Our three promises", "一人ひとりに合わせた進み方": "A pace that fits each child", "おうちでの練習も、無理なく": "Easy practice at home", "発表会で、大きな自信を": "Confidence through recitals", "コースと月謝": "Courses & monthly fees", "ちいさなピアニスト": "Little pianists", "こどもコース": "Kids course", "おとなコース": "Adult course", "発表会のこと": "About recitals", "Googleの口コミ": "Google reviews", "体験レッスンの流れ": "How the trial lesson works", "お申し込み": "Booking", "体験レッスン（30分）": "Trial lesson (30 min)", "ご入会はゆっくり決めて": "Take your time to decide", "よくあるご質問": "FAQ", "まずは、体験レッスンで教室の雰囲気を感じてください。": "Start with a trial lesson and feel the atmosphere.", "先生のこと": "Teacher", "体験レッスン": "Trial lesson", "教室の場所": "Location", "体験レッスンを申し込む": "Book a trial lesson", "月謝を見る": "See fees", "無料体験レッスン": "Free trial lesson", "英語が「好き」になる、はじめての英会話。": "A first English class kids will love.", "楽しいだけじゃない、「使える英語」が育つ3つの理由": "Three reasons kids grow real English skills", "話す時間がたっぷり": "Plenty of speaking time", "歌・ゲーム・絵本で": "Songs, games and picture books", "上達が見える": "Progress you can see", "クラスと料金": "Classes & fees", "ベビー": "Baby", "キンダー": "Kinder", "エレメンタリー": "Elementary", "アドバンス": "Advanced", "1回のレッスンの流れ（50分）": "One lesson (50 min)", "あいさつ・歌": "Greeting & song", "フォニックス": "Phonics", "今日のフレーズ": "Today's phrase", "ゲーム・絵本": "Games & books", "ふりかえり": "Review", "先生のご紹介": "Our teachers", "まずは無料体験レッスンへ！": "Join a free trial lesson!", "無料体験": "Free trial", "無料体験を申し込む": "Book a free trial", "話せる英語を、大人のペースで。": "Speak English — at your own pace.", "何のために、英語を学びますか？": "Why do you want to learn English?", "仕事で使いたい": "For work", "旅行で話したい": "For travel", "一からやり直したい": "Start over from basics", "資格を取りたい": "For exams", "忙しい大人でも、続けられる理由": "Why busy adults keep going", "完全マンツーマン": "Fully one-to-one", "予約・振替はスマホで": "Book and reschedule on your phone", "教室でも、オンラインでも": "In class or online", "料金プラン": "Plans & fees", "講師のご紹介": "Our teachers", "目的別コース": "Courses by goal", "料金": "Fees", "講師": "Teachers", "アクセス": "Access", "無料カウンセリング": "Free consultation", "無料カウンセリングを予約": "Book a free consultation", "無料カウンセリング相談": "Free consultation", "「わからない」を、その日のうちに「できた」に。": "From “I don’t get it” to “I did it” — on the same day.", "こんなお悩み、ありませんか？": "Sound familiar?", "まずは「どこでつまずいているか」を、一緒に見つけます。": "First, we find where your child is stuck.", "続けられて、成果が見える塾に。": "A school where progress shows.", "講師1人に、生徒は2人まで": "Up to two students per teacher", "学校の教科書・テスト範囲に合わせる": "Matched to school textbooks and tests", "授業がない日も、自習室が使える": "Study room open on non-lesson days", "毎回、同じリズムで。": "The same rhythm every time.", "前回の確認": "Review", "新しい単元・テスト対策": "New topics & test prep", "演習と質問": "Practice & questions", "宿題と次の目標": "Homework & next goal", "週1回から、無理なく通えます。": "From once a week.", "「わかった！」の顔が、いちばんの励みです。": "Their “I got it!” face keeps us going.", "通っているご家庭の声": "From our families", "入塾の前に、よく聞かれること": "Common questions", "まずは、無料体験授業へ。": "Start with a free trial lesson.", "体験授業": "Trial", "無料体験授業": "Free trial", "無料体験授業を申し込む": "Book a free trial lesson", "志望校合格まで、一緒に走り切る。": "We run with you to your dream school.", "合格実績": "Results", "合格へ導く、3つの指導方針": "Three principles for passing", "志望校から逆算した学習計画": "A plan worked back from your goal", "地元の入試に合わせた対策": "Prep for local entrance exams", "面談で、家庭と塾がひとつに": "Families and teachers as one team", "コースと料金": "Courses & fees", "中学受験コース": "Junior high entrance", "高校受験コース": "High school entrance", "大学受験コース": "University entrance", "年間スケジュール（中学3年）": "Yearly schedule (9th grade)", "受験は、ひとりで戦うものではありません。": "You don’t face exams alone.", "まずは無料体験授業と、学習相談へ。": "Start with a free trial and study consultation.", "コースを見る": "See courses", "料金を見る": "See fees", "電話する": "Call", "電話で問い合わせる": "Call us", "電話で相談する": "Call us", "Googleマップで見る": "View on Google Maps", "教室のご案内": "Access", "教室の毎日": "Our days"};
  function stdPack(){
    if(document.querySelector('meta[name=base][content^="S-"]'))return;
    var hd=document.querySelector('header');
    if(hd&&!hd.hasAttribute('data-noen')&&!document.getElementById('mihon-en')){var b=document.createElement('button');b.id='mihon-en';b.type='button';b.textContent='English';
      var tgt=hd.querySelector('.w,div')||hd;tgt.appendChild(b);var on=false;
      b.addEventListener('click',function(){on=!on;b.textContent=on?'日本語':'English';document.documentElement.lang=on?'en':'ja';
        document.querySelectorAll('h1,h2,h3,a,button,dt').forEach(function(el){if(el===b)return;var k=(el.dataset.jat!==undefined?el.dataset.jat:el.textContent).replace(/\s+/g,'').trim();
          var hit=null;Object.keys(EN).some(function(x){if(x.replace(/\s+/g,'')===k){hit=EN[x];return true}});
          if(!hit)return;if(el.dataset.jah===undefined){el.dataset.jah=el.innerHTML;el.dataset.jat=el.textContent}el.innerHTML=on?hit:el.dataset.jah})})}
    var foot=document.querySelector('footer');var imgs=[].slice.call(document.querySelectorAll('main img, body > section img, img')).map(function(i){return i.currentSrc||i.src}).filter(function(u){return /unsplash/.test(u)});
    imgs=imgs.filter(function(u,i){return imgs.indexOf(u)===i});
    if(foot&&imgs.length&&!document.getElementById('mihon-ig')){while(imgs.length<6)imgs=imgs.concat(imgs);var sec=document.createElement('section');sec.id='mihon-ig';
      sec.innerHTML='<div class="mig-w"><p class="mig-k">Instagram</p><h2>'+(/^\/a\d/.test(location.pathname)?'お店の毎日':'教室の毎日')+'</h2><div class="mig-g">'+imgs.slice(0,6).map(function(u){return '<span style="background-image:url('+u.replace(/w=\d+/,'w=500')+')"></span>'}).join('')+'</div><p class="mig-n">Instagramに投稿すると、ここにも自動で並びます。</p></div>';
      foot.parentNode.insertBefore(sec,foot)}
    css.textContent+='@media(max-width:700px){#mihon-en{position:fixed;right:12px;bottom:78px;z-index:60;background:#fff!important;color:#1B1F1D!important;box-shadow:0 4px 14px rgba(0,0,0,.18);margin:0}}#mihon-en{font:700 12px/1 system-ui,sans-serif;border:1px solid currentColor;background:transparent;color:inherit;border-radius:999px;padding:7px 10px;margin-left:8px;cursor:pointer;white-space:nowrap;flex:none}#mihon-ig{padding:64px 0}.mig-w{max-width:1100px;margin:0 auto;padding:0 22px}.mig-k{font-weight:700;font-size:13px;opacity:.7;margin:0}#mihon-ig h2{margin:4px 0 18px}.mig-g{display:grid;grid-template-columns:repeat(6,1fr);gap:6px}.mig-g span{display:block;aspect-ratio:1;background-size:cover;background-position:center;border-radius:8px}.mig-n{font-size:13px;opacity:.7;margin-top:10px}@media(max-width:700px){.mig-g{grid-template-columns:repeat(3,1fr)}}';
  }
  // 3プランの切り替え（12/7〜 /e5/ ＝3プランを選ぶ入口、/e5/simple/・/e5/standard/・/e5/premium/）
  (function(){
    var m=location.pathname.match(/\/([a-z]\d)\/(simple|standard|premium)\/?/);if(!m)return;
    var seg=m[1],tier=m[2],qs=location.search;if(tier==='standard')stdPack();
    var T=[['simple','シンプル'],['standard','スタンダード'],['premium','プレミアム']];
    var nav=document.createElement('nav');nav.className='mihon-tiers';nav.setAttribute('aria-label','プランを見比べる');
    nav.innerHTML='<a class="mt-back" href="/'+seg+'/'+qs+'">← 3つのプランを見比べる</a>'+T.map(function(x){var href='/'+seg+'/'+x[0]+'/'+qs;return '<a href="'+href+'"'+(x[0]===tier?' aria-current="page"':'')+'>'+x[1]+'</a>'}).join('');
    bar.appendChild(nav);
    var cur=PL[tier];
    var box=document.createElement('details');box.className='mihon-plan';
    var li=function(a){return a.map(function(x){return '<li>'+x+'</li>'}).join('')};
    box.innerHTML='<summary><b>'+cur.nm+'</b>'+(cur.rec?'<em>おすすめ</em>':'')+'<span>'+cur.cp+'</span><i>このプランでできること</i></summary>'+
     '<div class="mp-g"><div><h5>ホームページ</h5><ul>'+li(cur.hp)+'</ul></div><div><h5>毎月の運用（月額プラン）</h5><ul>'+li(cur.op)+'</ul></div></div>'+
     '<p class="mp-pr">'+cur.pr+'｜無料モニター（先着10店）は、HPプレミアムを完成版まで無料で制作します。</p>';
    bar.appendChild(box);
    css.textContent+='.mihon-plan{width:100%;max-width:880px;background:#fff;border:1px solid #e6d58a;border-radius:10px;padding:0;color:#3a2f00;text-align:left}.mihon-plan summary{list-style:none;cursor:pointer;display:flex;flex-wrap:wrap;align-items:center;gap:4px 10px;padding:10px 14px}.mihon-plan summary::-webkit-details-marker{display:none}.mihon-plan summary b{font-size:14px}.mihon-plan summary em{font-style:normal;font-size:11px;font-weight:700;background:#4a3b00;color:#FFE38A;border-radius:4px;padding:1px 6px}.mihon-plan summary span{font-weight:700}.mihon-plan summary i{font-style:normal;margin-left:auto;font-size:12px;color:#7a6a2a;text-decoration:underline}.mihon-plan[open] summary i{display:none}.mp-g{display:grid;grid-template-columns:1fr 1fr;gap:6px 22px;padding:0 14px}.mp-g h5{font-size:12px;margin:2px 0 4px;color:#7a6a2a}.mp-g ul{margin:0 0 8px;padding-left:1.2em}.mp-g li{margin:1px 0}.mp-pr{margin:0;padding:8px 14px 10px;border-top:1px dashed #e6d58a;font-size:12px;color:#5a4a10}@media(max-width:600px){.mp-g{grid-template-columns:1fr}.mihon-plan summary>span{width:100%;font-size:12px}.mihon-plan summary{padding:6px 10px}.mihon-tiers{gap:4px}.mihon-tiers a{font-size:12px!important;padding:2px 9px!important}.mihon-tiers .mt-back{width:100%!important;text-align:center}}.mihon-tiers{display:flex;gap:6px;align-items:center;flex-wrap:wrap;width:100%;justify-content:center}.mihon-tiers .mt-back{font-size:12px!important;background:transparent!important;border:0!important;text-decoration:underline;margin-right:6px}.mihon-tiers a{font:700 13px/1.5 system-ui,sans-serif!important;background:#fff!important;color:#4a3b00!important;border:1px solid #d9c56a;padding:3px 12px!important;border-radius:999px!important;font-weight:700;width:auto!important}.mihon-tiers a[aria-current]{background:#4a3b00!important;color:#FFE38A!important;border-color:#4a3b00}';
  })();
  if(id){fetch(DATA+id+'.json',{cache:'no-store'}).then(function(r){return r.ok?r.json():null}).then(function(d){if(d)apply(d)}).catch(function(){}).then(function(){reveal();jaPhrase()});}
  else{apply({});reveal();jaPhrase();}
  // 表示アニメーション（.rv → .on）
  var io='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'}):null;
  document.querySelectorAll('.rv').forEach(function(el){io?io.observe(el):el.classList.add('on')});
})();
