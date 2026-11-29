/* Tiny client-side site search over /assets/data/search-index.json (safe DOM building, no innerHTML). */
(function(){
  'use strict';
  var form=document.getElementById('search-form'),out=document.getElementById('results'),cnt=document.getElementById('result-count'),inp=document.getElementById('q');
  if(!form)return;
  var index=null;
  function norm(s){return String(s||'').toLowerCase()}
  function run(q){
    out.textContent='';q=norm(q).trim();
    if(!q){cnt.textContent='Type something to search this site.';return;}
    var terms=q.split(/\s+/),res=[];
    index.forEach(function(p){
      var hay=norm(p.title+' '+p.description+' '+p.keywords),score=0;
      terms.forEach(function(t){if(norm(p.title).indexOf(t)>-1)score+=3;if(hay.indexOf(t)>-1)score+=1;});
      if(score)res.push({p:p,s:score});
    });
    res.sort(function(a,b){return b.s-a.s});
    cnt.textContent=res.length?res.length+' result'+(res.length>1?'s':'')+' for “'+q+'”':'No results for “'+q+'”.';
    res.forEach(function(r){
      var li=document.createElement('li'),a=document.createElement('a'),p=document.createElement('p');
      a.href=r.p.url;a.textContent=r.p.title;p.textContent=r.p.description;p.className='muted';
      li.className='card';li.appendChild(a);li.appendChild(p);out.appendChild(li);
    });
  }
  fetch('/assets/data/search-index.json').then(function(r){return r.json()}).then(function(d){
    index=d;var q=new URLSearchParams(location.search).get('q')||'';inp.value=q;run(q);
  }).catch(function(){cnt.textContent='Search is unavailable right now. Use the site menu instead.';});
  form.addEventListener('submit',function(e){e.preventDefault();if(!index)return;history.replaceState(null,'','?q='+encodeURIComponent(inp.value));run(inp.value);});
})();
