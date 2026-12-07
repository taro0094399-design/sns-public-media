(()=>{const W=innerWidth,H=innerHeight;const vis=e=>{const r=e.getBoundingClientRect();return r.width>W*0.5&&r.height>120};
const txt=e=>(e.innerText||'').replace(/\s+/g,' ').trim();
let root=document.querySelector('main')||document.body;
// descend while single big child
for(let i=0;i<4;i++){const k=[...root.children].filter(vis);if(k.length===1&&k[0].children.length>1)root=k[0];else break}
let secs=[...root.children].filter(vis);
if(secs.length<3){const all=[...document.querySelectorAll('section,article>div,main>div,[class*=section],[class*=Section]')].filter(vis);secs=all.filter(a=>!all.some(b=>b!==a&&b.contains(a)))}
const y0=scrollY;
const desc=secs.slice(0,22).map(s=>{const r=s.getBoundingClientRect();const top=Math.round(r.top+y0);const h=Math.round(r.height);
const imgs=[...s.querySelectorAll('img,picture,video,canvas,svg')].filter(m=>{const q=m.getBoundingClientRect();return q.width*q.height>40000});
const vid=s.querySelector('video,iframe[src*=youtube],iframe[src*=vimeo]')?'V':'';
const hd=s.querySelector('h1,h2,h3');const hdt=hd?txt(hd).slice(0,28):'';
const btn=[...s.querySelectorAll('a,button')].filter(a=>/予約|申込|申し込|問い合わせ|問合せ|購入|カート|資料|無料|体験|見学|相談|book|reserv|contact|shop|buy|get started|sign up|try|start/i.test(txt(a))).length;
// columns guess: max count of siblings in a row
let cols=1;s.querySelectorAll('ul,ol,div').forEach(d=>{const c=[...d.children].filter(x=>x.getBoundingClientRect().width>80);if(c.length>=2){const t=c[0].getBoundingClientRect().top;const n=c.filter(x=>Math.abs(x.getBoundingClientRect().top-t)<4).length;if(n>cols&&n<9)cols=n}});
const bg=getComputedStyle(s).backgroundColor;const tl=txt(s).length;
const area=imgs.reduce((a,m)=>{const q=m.getBoundingClientRect();return a+q.width*q.height},0)/(r.width*r.height||1);
const hscroll=[...s.querySelectorAll('*')].some(x=>x.scrollWidth>x.clientWidth+40&&/auto|scroll/.test(getComputedStyle(x).overflowX));
return {top,h,hd:hdt,img:imgs.length,ia:+area.toFixed(2),vid,cols,cta:btn,tl,bg:bg.replace(/rgba?\(|\)| /g,''),hs:hscroll?1:0}});
const hdr=document.querySelector('header')||document.querySelector('[class*=header],[id*=header]');
let nav={};if(hdr){const st=getComputedStyle(hdr);nav={pos:st.position,h:Math.round(hdr.getBoundingClientRect().height),links:[...hdr.querySelectorAll('a')].filter(a=>a.getBoundingClientRect().width>0).length,burger:!!hdr.querySelector('[class*=burger],[class*=menu-btn],[class*=hamburger],[aria-label*=menu i],[aria-label*=メニュー]'),cta:[...hdr.querySelectorAll('a,button')].filter(a=>/予約|申込|問い合わせ|購入|カート|資料|無料|体験|相談|book|reserv|contact|shop|cart/i.test(txt(a))).map(a=>txt(a).slice(0,10)).slice(0,3)}}
const h1=document.querySelector('h1');const cs=e=>e?getComputedStyle(e):null;
const fv={video:!![...document.querySelectorAll('video')].find(v=>v.getBoundingClientRect().top<H&&v.getBoundingClientRect().width>W*0.4),bigimg:[...document.querySelectorAll('img,picture')].filter(m=>{const q=m.getBoundingClientRect();return q.top<H&&q.width*q.height>W*H*0.3}).length,h1:h1?txt(h1).slice(0,40):'',h1size:h1?cs(h1).fontSize:'',slider:!!document.querySelector('.swiper,.slick-slider,.splide,[class*=carousel],[class*=slider]')};
return JSON.stringify({u:location.host+location.pathname,t:document.title.slice(0,40),docH:document.documentElement.scrollHeight,font:{body:cs(document.body).fontFamily.split(',')[0],h:(cs(document.querySelector('h1,h2'))||{}).fontFamily?.split(',')[0]},bodyBg:cs(document.body).backgroundColor,nav,fv,n:secs.length,secs:desc})})()
