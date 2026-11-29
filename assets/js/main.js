/* imalimrans.iam.bd — vanilla JS, progressive enhancement only. All content works without JS. */
(function(){
  'use strict';
  var doc=document,root=doc.documentElement;
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine=window.matchMedia&&window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  /* Theme toggle */
  var tbtn=doc.getElementById('theme-btn');
  function themeLabel(){var l=root.getAttribute('data-theme')==='light';tbtn.setAttribute('aria-label',l?'Switch to dark theme':'Switch to light theme');}
  if(tbtn){themeLabel();tbtn.addEventListener('click',function(){
    var n=root.getAttribute('data-theme')==='light'?'dark':'light';
    root.setAttribute('data-theme',n);try{localStorage.setItem('theme',n)}catch(e){}themeLabel();
    var m=doc.querySelector('meta[name="color-scheme"]');if(m)m.content=n;
  });}

  /* Official-website toast: auto-hides via CSS after ~10s; X dismisses early */
  var tx=doc.getElementById('toast-x'),tt=doc.getElementById('official-toast');
  if(tx&&tt){tx.addEventListener('click',function(){tt.hidden=true});setTimeout(function(){tt.hidden=true},10500);}

  /* Mobile menu */
  var nb=doc.getElementById('nav-toggle'),nav=doc.getElementById('site-nav');
  if(nb&&nav){
    var set=function(o){nav.classList.toggle('open',o);nb.setAttribute('aria-expanded',o);nb.setAttribute('aria-label',o?'Close menu':'Open menu');};
    nb.addEventListener('click',function(){set(!nav.classList.contains('open'))});
    doc.addEventListener('keydown',function(e){if(e.key==='Escape'&&nav.classList.contains('open')){set(false);nb.focus();}});
    nav.addEventListener('click',function(e){if(e.target.tagName==='A')set(false)});
  }

  /* Scroll reveal */
  var rv=doc.querySelectorAll('.reveal');
  if('IntersectionObserver' in window&&!reduce){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}})},{rootMargin:'0px 0px -8% 0px',threshold:.08});
    rv.forEach(function(el,i){el.style.transitionDelay=(i%4)*70+'ms';io.observe(el)});
  } else {rv.forEach(function(el){el.classList.add('in')})}

  /* Scroll progress bar (rAF throttled) */
  var bar=doc.getElementById('progress'),tick=false;
  function prog(){var h=root.scrollHeight-window.innerHeight;bar.style.transform='scaleX('+(h>0?Math.min(1,window.scrollY/h):0)+')';tick=false;}
  if(bar){window.addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(prog)}},{passive:true});prog();}

  /* 3D tilt + spotlight (fine pointers only) */
  if(fine&&!reduce){
    doc.querySelectorAll('[data-tilt]').forEach(function(el){
      var raf=0;
      el.addEventListener('pointermove',function(e){
        var r=el.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;
        cancelAnimationFrame(raf);raf=requestAnimationFrame(function(){
          el.style.setProperty('--ry',((x-.5)*10).toFixed(2)+'deg');
          el.style.setProperty('--rx',((.5-y)*10).toFixed(2)+'deg');
          el.style.setProperty('--mx',(x*100).toFixed(1)+'%');el.style.setProperty('--my',(y*100).toFixed(1)+'%');
        });
      });
      el.addEventListener('pointerleave',function(){cancelAnimationFrame(raf);el.style.setProperty('--rx','0deg');el.style.setProperty('--ry','0deg');});
    });
    var st=doc.querySelector('.stage .scene');
    if(st){var sg=st.parentNode;sg.addEventListener('pointermove',function(e){
      var r=sg.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
      st.style.setProperty('--ry',(x*22).toFixed(1)+'deg');st.style.setProperty('--rx',(-y*22).toFixed(1)+'deg');});
      sg.addEventListener('pointerleave',function(){st.style.setProperty('--rx','0deg');st.style.setProperty('--ry','0deg');});}
  }

  /* Project filters */
  var fb=doc.querySelectorAll('.filters button');
  if(fb.length){
    var items=doc.querySelectorAll('[data-cat]');
    fb.forEach(function(b){b.addEventListener('click',function(){
      fb.forEach(function(x){x.setAttribute('aria-pressed','false')});b.setAttribute('aria-pressed','true');
      var f=b.getAttribute('data-filter'),n=0;
      items.forEach(function(it){var show=f==='all'||it.getAttribute('data-cat').split(' ').indexOf(f)>-1;it.hidden=!show;if(show)n++;});
      var live=doc.getElementById('filter-count');if(live)live.textContent=n+' project'+(n===1?'':'s')+' shown';
    })});
  }

  /* Contact form: validation, sanitising, honeypot, time-trap, rate limit, AJAX relay with graceful fallback */
  var form=doc.getElementById('contact-form');
  if(form){
    var status=doc.getElementById('form-status'),t0=Date.now();
    var clean=function(s,max){return String(s||'').replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g,'').replace(/<[^>]*>/g,'').replace(/[<>]/g,'').trim().slice(0,max);};
    var rules={name:[2,80],email:[5,120],subject:[3,120],message:[10,3000]};
    var emailRe=/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
    var setErr=function(f,msg){var i=form.elements[f],e=doc.getElementById('err-'+f);i.setAttribute('aria-invalid',msg?'true':'false');e.textContent=msg||'';return !msg;};
    if(location.search.indexOf('sent=1')>-1){status.textContent='Thank you — your message was sent. You will get a reply by email.';status.setAttribute('role','status');}
    form.addEventListener('submit',function(ev){
      ev.preventDefault();var ok=true,first=null,data={};
      Object.keys(rules).forEach(function(k){
        var v=clean(form.elements[k].value,rules[k][1]),msg='';
        if(v.length<rules[k][0])msg='Please enter at least '+rules[k][0]+' characters.';
        else if(k==='email'&&!emailRe.test(v))msg='Please enter a valid email address.';
        if(!setErr(k,msg)){ok=false;if(!first)first=form.elements[k];}data[k]=v;
      });
      if(!ok){first.focus();return;}
      if(form.elements._honey.value||Date.now()-t0<3000){status.textContent='Submission blocked as suspected spam.';return;}
      var last=0;try{last=+localStorage.getItem('cf_last')||0}catch(e){}
      if(Date.now()-last<60000){status.textContent='Please wait a minute before sending another message.';return;}
      var btn=form.querySelector('button[type=submit]');btn.disabled=true;status.textContent='Sending…';
      var body=new FormData();Object.keys(data).forEach(function(k){body.append(k,data[k])});
      body.append('_subject','[imalimrans.iam.bd] '+data.subject);body.append('_template','table');body.append('_captcha','false');
      fetch(form.getAttribute('data-ajax'),{method:'POST',body:body,headers:{'Accept':'application/json'}})
        .then(function(r){return r.json()})
        .then(function(j){
          if(j&&(j.success===true||j.success==='true')){try{localStorage.setItem('cf_last',Date.now())}catch(e){}form.reset();status.textContent='Thank you — your message was sent.';}
          else throw new Error(j&&j.message||'failed');
        })
        .catch(function(){
          var a=doc.createElement('a');a.href='mailto:emailimalimrans@gmail.com?subject='+encodeURIComponent(data.subject)+'&body='+encodeURIComponent(data.message);a.textContent='send it by email instead';
          status.textContent='The form service could not be reached. You can ';status.appendChild(a);status.appendChild(doc.createTextNode('.'));
        })
        .then(function(){btn.disabled=false});
    });
  }
})();
