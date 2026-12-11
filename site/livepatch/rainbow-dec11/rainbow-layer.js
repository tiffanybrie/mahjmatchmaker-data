(function(){function go(){try{
 // 5. wrap "Your" in Find Your Mat-ch live headings so it takes #d6608c
 document.querySelectorAll('.mmh h1, #fymx h1 .nb, .mml .fym b').forEach(function(el){
  if(el.querySelector('.rb-your'))return;
  var w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT),n;
  while(n=w.nextNode()){var i=n.nodeValue.indexOf('Your');if(i>-1&&/Find\s*$/.test(n.nodeValue.slice(0,i))){var r=n.splitText(i);r.splitText(4);var s=document.createElement('span');s.className='rb-your';r.parentNode.replaceChild(s,r);s.appendChild(r);break}}
 });
 // 7. wording: "or browse my Match Albums" -> "or browse our match albums"
 document.querySelectorAll('a.mmh-alt').forEach(function(a){if(/browse my Match Albums/.test(a.textContent))a.textContent=a.textContent.replace('browse my Match Albums','browse our match albums')});
}catch(e){}}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();})();
