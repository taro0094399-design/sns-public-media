// ブラウザ（Cloudflareの管理画面のタブ）で動く：GitHubのraw（HTML・spec）とInstagramの画像から、Cloudflare Pagesに上げるzipを作る。
// 使い方：await (await fetch(RAW+'deploy/zipbuild.js')).text() を eval → await window.ZB.build(RAW+'deploy/dm/', imgs) → Blob
(function(){
const T=new Uint32Array(256);for(let n=0;n<256;n++){let c=n;for(let k=0;k<8;k++)c=c&1?0xEDB88320^(c>>>1):c>>>1;T[n]=c>>>0}
const crc=b=>{let c=0xFFFFFFFF;for(let i=0;i<b.length;i++)c=T[(c^b[i])&255]^(c>>>8);return (c^0xFFFFFFFF)>>>0};
function zip(files){const enc=new TextEncoder();let parts=[],cen=[],off=0;for(const [name,data] of files){const nb=enc.encode(name),c=crc(data),sz=data.length;
const lh=new DataView(new ArrayBuffer(30));lh.setUint32(0,0x04034b50,true);lh.setUint16(4,20,true);lh.setUint16(6,0x0800,true);lh.setUint16(8,0,true);lh.setUint32(14,c,true);lh.setUint32(18,sz,true);lh.setUint32(22,sz,true);lh.setUint16(26,nb.length,true);
parts.push(new Uint8Array(lh.buffer),nb,data);const ch=new DataView(new ArrayBuffer(46));ch.setUint32(0,0x02014b50,true);ch.setUint16(4,20,true);ch.setUint16(6,20,true);ch.setUint16(8,0x0800,true);ch.setUint32(16,c,true);ch.setUint32(20,sz,true);ch.setUint32(24,sz,true);ch.setUint16(28,nb.length,true);ch.setUint32(42,off,true);
cen.push(new Uint8Array(ch.buffer),nb);off+=30+nb.length+sz}const cs=cen.reduce((a,b)=>a+b.length,0);const ed=new DataView(new ArrayBuffer(22));ed.setUint32(0,0x06054b50,true);ed.setUint16(8,files.length,true);ed.setUint16(10,files.length,true);ed.setUint32(12,cs,true);ed.setUint32(16,off,true);
return new Blob([...parts,...cen,new Uint8Array(ed.buffer)],{type:'application/zip'})}
async function crop(url,c){const bm=await createImageBitmap(await (await fetch(url)).blob());const W=bm.width,H=bm.height;let x,y,w,h,ow,oh;
if(c==='sq'){const s=Math.min(W,H);x=(W-s)/2;y=(H-s)/2;w=h=s;ow=oh=Math.min(1080,s)}
else if(c==='w'){w=W;h=Math.min(H,W*9/16);if(h<W*9/16){w=h*16/9}x=(W-w)/2;y=(H-h)/2;ow=Math.min(1600,w);oh=ow*h/w}
else{x=c[0]*W;y=c[1]*H;w=c[2]*W;h=c[3]*H;ow=Math.min(1200,w);oh=ow*h/w}
const cv=new OffscreenCanvas(Math.round(ow),Math.round(oh));cv.getContext('2d').drawImage(bm,x,y,w,h,0,0,cv.width,cv.height);
return new Uint8Array(await (await cv.convertToBlob({type:'image/jpeg',quality:.86})).arrayBuffer())}
async function build(base,imgs,log){const spec=await (await fetch(base+'spec.json')).json();const files=[];const enc=new TextEncoder();
files.push(['index.html',enc.encode(await (await fetch(base+'index.html')).text())]);
for(const [slug,s] of Object.entries(spec.shops)){files.push([slug+'/index.html',enc.encode(await (await fetch(base+slug+'/index.html')).text())]);
for(const [name,key,c] of s.crops){const u=(imgs[slug]||{})[key];if(!u){(log||[]).push('missing '+slug+'/'+key);continue}try{files.push([slug+'/img/'+name+'.jpg',await crop(u,c)])}catch(e){(log||[]).push('fail '+slug+'/'+key+' '+e)}}}
return zip(files)}
window.ZB={build,zip,crop};
})();
