/* 굿모닝펫 홈페이지 미리보기 v3 — 메뉴 · 사진 넘김 · 숫자 올라가기 · 체크리스트 · 오늘 운영 */
(function(){
  'use strict';
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* 모바일 메뉴 */
  var dr = document.getElementById('drawer');
  function setDr(o){ if(!dr) return; dr.classList.toggle('open',o); dr.setAttribute('aria-hidden', o?'false':'true'); document.body.style.overflow = o?'hidden':''; }
  document.querySelectorAll('[data-open-menu]').forEach(function(b){ b.addEventListener('click',function(){ setDr(true); }); });
  if(dr){
    dr.addEventListener('click',function(e){ if(e.target===dr || e.target.closest('[data-close-menu]') || e.target.closest('a')) setDr(false); });
    document.addEventListener('keydown',function(e){ if(e.key==='Escape') setDr(false); });
  }

  /* 사진 넘김 */
  document.querySelectorAll('.slider').forEach(function(sl){
    var s = sl.querySelectorAll('.slide'), dots = sl.querySelectorAll('.dots button'), i = 0, t;
    function go(n){ s[i].classList.remove('on'); dots[i] && dots[i].classList.remove('on'); i=(n+s.length)%s.length; s[i].classList.add('on'); dots[i] && dots[i].classList.add('on'); }
    dots.forEach(function(d,k){ d.addEventListener('click',function(){ go(k); clearInterval(t); }); });
    if(!reduce && s.length>1) t = setInterval(function(){ go(i+1); }, 4500);
  });

  /* 오늘 운영 (한국 시간) */
  var td = document.getElementById('today');
  if(td){
    var now = new Date(Date.now() + (9*60 + new Date().getTimezoneOffset())*60000);
    var d = now.getDay(), h = now.getHours() + now.getMinutes()/60;
    var nm = ['일','월','화','수','목','금','토'][d], msg;
    if(d>=1 && d<=3){
      if(h<9) msg = '오늘('+nm+') 진료일 · 오전 9시 진료 시작';
      else if(h<12) msg = '지금 진료 중 · 오전 12시까지';
      else if(h<13) msg = '오전 진료 마감 · 오후 1~2시 점심';
      else if(h<14) msg = '점심시간 · 오후 2시부터 다시 업무';
      else msg = (d===3 ? '오늘(수) 오후는 수술 없음' : '오늘('+nm+') 오후는 수술 시간');
    } else if(d===4) msg = '오늘(목) 진료 없음 · 물품 구매·수령만';
    else msg = '오늘('+nm+') 더 나은 진료를 위한 시간';
    td.textContent = msg;
  }

  /* 숫자 1부터 올라가기 + 2003→2026 */
  function fmt(n){ return n.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  function run(el){
    var to = +el.getAttribute('data-to'), from = +(el.getAttribute('data-from')||1), dur = +(el.getAttribute('data-dur')||2200), yr = el.hasAttribute('data-year');
    if(reduce){ el.textContent = yr ? to : fmt(to); return; }
    var st = null;
    function f(ts){ if(!st) st = ts; var p = Math.min(1,(ts-st)/dur), e = 1-Math.pow(1-p,3), v = Math.round(from + (to-from)*e); el.textContent = yr ? v : fmt(v); if(p<1) requestAnimationFrame(f); }
    requestAnimationFrame(f);
  }
  var bars = document.querySelectorAll('.cb-line .bar i');
  var cnt = document.querySelectorAll('[data-to]');
  if('IntersectionObserver' in window){
    var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ run(e.target); io.unobserve(e.target); } }); },{threshold:.4});
    cnt.forEach(function(c){ io.observe(c); });
    var ro = new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); ro.unobserve(e.target); } }); },{threshold:.12});
    document.querySelectorAll('.rv').forEach(function(r){ ro.observe(r); });
  } else { cnt.forEach(run); document.querySelectorAll('.rv').forEach(function(r){ r.classList.add('in'); }); }
  if(!reduce) bars.forEach(function(b){ b.animate([{transform:'scaleX(0)'},{transform:'scaleX(1)'}],{duration:2200,easing:'cubic-bezier(.2,.7,.2,1)'}); });

  /* 체크리스트 */
  document.querySelectorAll('[data-check]').forEach(function(box){
    var ins = box.querySelectorAll('input'), out = box.parentNode.querySelector('.check-done');
    function upd(){ var n = 0; ins.forEach(function(i){ if(i.checked) n++; }); if(out) out.textContent = n===ins.length ? '모두 준비했어요. 편하게 오세요!' : (n + ' / ' + ins.length + ' 준비했어요'); }
    ins.forEach(function(i){ i.addEventListener('change',upd); }); upd();
  });
})();
