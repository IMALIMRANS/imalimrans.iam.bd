/* enhance-ui.js : glass side menu + story toggle. Load after main.js */
(function(){
  var root=document.documentElement,btn=document.getElementById('menuBtn'),nav=document.getElementById('nav');
  if(btn&&nav){
    var home=document.createComment('nav-home');nav.parentNode.insertBefore(home,nav);
    var back=document.createElement('div');back.className='msi-backdrop';document.body.appendChild(back);
    var head=document.createElement('div');head.className='msi-drawer-head';
    head.innerHTML='<span>Menu</span><button type="button" class="msi-close" aria-label="Close menu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><line x1="6" y1="6" x2="18" y2="18"/><line x1="18" y1="6" x2="6" y2="18"/></svg></button>';
    nav.insertBefore(head,nav.firstChild);
    [].forEach.call(nav.querySelectorAll('a'),function(a,i){a.style.setProperty('--i',i)});
    var mobile=false;
    function isMobile(){return getComputedStyle(btn).display!=='none'}
    function sync(){
      var m=isMobile();if(m===mobile)return;mobile=m;
      root.classList.toggle('msi-mobile',m);
      if(m){document.body.appendChild(nav)}else{home.parentNode.insertBefore(nav,home.nextSibling);close()}
    }
    function open(){root.classList.add('msi-menu-open');btn.setAttribute('aria-expanded','true');btn.setAttribute('aria-label','Close menu');var c=head.querySelector('.msi-close');setTimeout(function(){c&&c.focus()},50)}
    function close(){if(!root.classList.contains('msi-menu-open'))return;root.classList.remove('msi-menu-open');btn.setAttribute('aria-expanded','false');btn.setAttribute('aria-label','Open menu');btn.focus()}
    document.addEventListener('click',function(e){
      if(!mobile||!btn.contains(e.target))return;
      e.stopPropagation();e.preventDefault();
      root.classList.contains('msi-menu-open')?close():open();
    },true);
    back.addEventListener('click',close);
    head.querySelector('.msi-close').addEventListener('click',close);
    nav.addEventListener('click',function(e){if(e.target.closest('a'))root.classList.remove('msi-menu-open')});
    document.addEventListener('keydown',function(e){if(e.key==='Escape')close()});
    window.addEventListener('resize',sync);sync();
  }
  var body=document.querySelector('.story-body');
  if(body){
    var t=document.createElement('button');t.type='button';t.className='story-more';t.setAttribute('aria-expanded','false');
    t.innerHTML='<span>Read full story</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"/></svg>';
    body.parentNode.appendChild(t);
    t.addEventListener('click',function(){var o=body.classList.toggle('open');t.setAttribute('aria-expanded',o);t.firstChild.textContent=o?'Show less':'Read full story'});
  }
})();