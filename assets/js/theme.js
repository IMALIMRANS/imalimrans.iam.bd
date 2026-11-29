/* Runs first (tiny, blocking): applies saved/system theme and flags JS support, preventing flashes. */
(function(){
  var d=document.documentElement;d.className+=' js';
  var t=null;try{t=localStorage.getItem('theme')}catch(e){}
  if(!t){t=window.matchMedia&&window.matchMedia('(prefers-color-scheme: light)').matches?'light':'dark'}
  d.setAttribute('data-theme',t);
})();
