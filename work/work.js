/* 한·영 전환: data-en(내용) · data-en-ph(placeholder) · data-en-alt · data-en-aria · data-en-title(title 속성)
   언어는 주소 ?lang=en 에만 둠(브라우저 저장소 안 씀) */
(function(){
  const MAP={'data-en':'innerHTML','data-en-ph':'placeholder','data-en-alt':'alt','data-en-aria':'aria-label','data-en-title':'title'};
  const els=[...document.querySelectorAll('[data-en],[data-en-ph],[data-en-alt],[data-en-aria],[data-en-title]')];
  const read=(el,p)=>p==='innerHTML'?el.innerHTML:(el.getAttribute(p)||'');
  const write=(el,p,v)=>p==='innerHTML'?(el.innerHTML=v):el.setAttribute(p,v);
  els.forEach(el=>{for(const a in MAP){if(el.hasAttribute(a))el['_ko_'+a]=read(el,MAP[a]);}});
  function apply(lang){
    window.LANG=lang;document.documentElement.lang=lang;
    els.forEach(el=>{for(const a in MAP){if(el.hasAttribute(a))write(el,MAP[a],lang==='en'?el.getAttribute(a):el['_ko_'+a]);}});
    document.querySelectorAll('a[data-home]').forEach(a=>a.setAttribute('href',lang==='en'?'../../en/#work':'../../#work'));
    document.querySelectorAll('a[href^="../"]:not([data-home])').forEach(a=>{if(!a._base)a._base=a.getAttribute('href').split('?')[0];a.setAttribute('href',a._base+(lang==='en'?'?lang=en':''));});
    document.querySelectorAll('button.lang').forEach(b=>{b.textContent=lang==='en'?'KO':'EN';b.setAttribute('aria-label',lang==='en'?'Korean':'English');});
    const u=new URL(location.href);if(lang==='en')u.searchParams.set('lang','en');else u.searchParams.delete('lang');
    history.replaceState(null,'',u);
    document.dispatchEvent(new CustomEvent('langchange',{detail:lang}));
  }
  window.T=(ko,en)=>window.LANG==='en'?en:ko;
  document.querySelectorAll('button.lang').forEach(b=>b.addEventListener('click',()=>apply(window.LANG==='en'?'ko':'en')));
  apply(new URLSearchParams(location.search).get('lang')==='en'?'en':'ko');
})();
