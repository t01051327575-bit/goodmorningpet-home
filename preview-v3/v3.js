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
    var ymd = now.getFullYear() + '-' + String(now.getMonth()+1).padStart(2,'0') + '-' + String(now.getDate()).padStart(2,'0');
    var nm = ['일','월','화','수','목','금','토'][d], msg;
    /* 연말 — 12/22~24는 진료 없이 물품 구매·수령(목요일과 같음), 12/25~27은 정기휴진 */
    var SHOP = { '2026-12-22':1, '2026-12-23':1, '2026-12-24':1 };
    var OFF = { '2026-12-25':1, '2026-12-26':1, '2026-12-27':1 };
    /* 12/21(월)은 오후 5시에 비대기 접수·진료를 마쳤습니다 */
    var CLOSED_EARLY = { '2026-12-21': 17 };
    if(SHOP[ymd]){
      msg = (h>=9 && h<17) ? '오늘 진료 없음 · 사료·약·영양제 등 물품 구매·수령 가능'
                           : '오늘 진료 없음 · 물품 구매·수령은 오전 9시~오후 5시';
    } else if(OFF[ymd]){
      msg = '오늘 연말 정기휴진 · 외부 무인 키오스크 24시간';
    } else if(d>=1 && d<=3){
      if(CLOSED_EARLY[ymd] && h>=CLOSED_EARLY[ymd]) msg = '비대기 마감 · 오늘 진료 종료';
      else if(h<9) msg = '오늘('+nm+') 진료일 · 오전 9시 진료 시작';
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
  /* 내원 전 자가 체크 */
  document.querySelectorAll('[data-triage]').forEach(function(box){
    var cb = box.querySelectorAll('input[data-grp]'), f = box.querySelectorAll('[data-f]'), pre = box.querySelector('[data-sum]'), msg = box.querySelector('[data-msg]');
    function val(k){ var e = box.querySelector('[data-f="'+k+'"]'); return e ? e.value.trim() : ''; }
    function picked(g){ var a = []; cb.forEach(function(c){ if(c.dataset.grp===g && c.checked) a.push(c.value); }); return a; }
    function upd(){
      var r = picked('red'), o = picked('org');
      box.querySelectorAll('[data-out]').forEach(function(x){ x.classList.toggle('on', (x.dataset.out==='red'? r : o).length>0); });
      var L = ['[굿모닝펫 사전 문의]'];
      L.push('아이: ' + (val('name')||'(이름)') + (val('kind') ? ' / ' + val('kind') : ''));
      if(val('sym')) L.push('증상: ' + val('sym'));
      if(val('since')) L.push('시작: ' + val('since'));
      if(val('eat')) L.push('밥·배변: ' + val('eat'));
      if(val('med')) L.push('먹는 약: ' + val('med'));
      if(r.length) L.push('응급 체크: ' + r.join(', '));
      if(o.length) L.push('체크한 증상: ' + o.join(', '));
      L.push('문의: ' + (val('want')||'비예약 대기로 가도 되는지 궁금해요'));
      if(pre) pre.textContent = L.join('\n');
    }
    cb.forEach(function(c){ c.addEventListener('change',upd); });
    f.forEach(function(x){ x.addEventListener('input',upd); x.addEventListener('change',upd); });
    upd();
    var btn = box.querySelector('[data-copy]');
    if(btn) btn.addEventListener('click',function(){
      var t = pre ? pre.textContent : '';
      function ok(){ if(msg) msg.textContent = '복사했어요. 카카오톡 goodpet 대화창에 붙여 넣어 보내 주세요.'; }
      function fb(){ var ta = document.createElement('textarea'); ta.value = t; ta.setAttribute('readonly',''); ta.style.position='fixed'; ta.style.opacity='0'; document.body.appendChild(ta); ta.select(); try{ document.execCommand('copy'); ok(); }catch(e){ if(msg) msg.textContent = '복사가 안 되면 위 글을 길게 눌러 복사해 주세요.'; } document.body.removeChild(ta); }
      if(navigator.clipboard && window.isSecureContext){ navigator.clipboard.writeText(t).then(ok, fb); } else fb();
    });
  });
  /* 휴대폰 상단 한 줄 안내 돌리기 */
  (function(){
    var tb = document.querySelector('.topbar .tb-l'); if(!tb) return;
    var it = tb.children, k = 0; if(!it.length) return; it[0].classList.add('on');
    setInterval(function(){ if(window.innerWidth > 900) return; it[k].classList.remove('on'); k = (k+1) % it.length; it[k].classList.add('on'); }, reduce ? 6000 : 3500);
  })();
})();
