
(function(){
 var red=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
 var r=document.querySelector('.reel');
 if(r){
  var sl=[].slice.call(r.querySelectorAll('.s')),i=0,cap=document.getElementById('nowt'),no=r.querySelector('.no'),ln=r.querySelector('.slash');
  function show(n){
   sl.forEach(function(x){x.classList.remove('was')});
   sl[i].classList.remove('on');sl[i].classList.add('was');
   i=n;var s=sl[i];s.classList.remove('on');void s.offsetWidth;s.classList.add('on');
   ln.classList.remove('go');void ln.offsetWidth;ln.classList.add('go');
   cap.classList.add('fade');
   setTimeout(function(){cap.textContent=s.dataset.t;no.textContent=s.dataset.n;cap.classList.remove('fade')},650);
  }
  if(!red){setInterval(function(){if(!document.hidden)show((i+1)%sl.length)},3000)}
 }
 document.querySelectorAll('[data-row]').forEach(function(c){
  var row=document.getElementById(c.dataset.row);
  c.querySelectorAll('[data-mv]').forEach(function(x){x.addEventListener('click',function(){row.scrollBy({left:(+x.dataset.mv)*row.clientWidth*.8,behavior:red?'auto':'smooth'})})});
 });
 document.querySelectorAll('.tabs').forEach(function(g){
  var tb=g.querySelectorAll('button'),box=g.nextElementSibling;
  tb.forEach(function(x){x.addEventListener('click',function(){
   tb.forEach(function(y){y.setAttribute('aria-pressed',y===x?'true':'false')});
   var k=x.dataset.k;box.querySelectorAll('[data-kind]').forEach(function(li){li.hidden=!(k==='all'||li.dataset.kind===k)});
   box.scrollTop=0;
  })});
 });
 if('IntersectionObserver' in window&&!red){
  var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}})},{threshold:.12});
  document.querySelectorAll('.rv').forEach(function(el){io.observe(el)});
 }else{document.querySelectorAll('.rv').forEach(function(el){el.classList.add('in')})}
})();
