// Dec 1 2026 (OVERDUE "NEW ALBUM (f)"): add Sadie Jane, Deco Indigo, Deco Mulberry to the hub + colour pages. Idempotent.
window.HUBFIX=(function(){
const CDN='https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@';
const A={
 'sadie-jane':{brand:'Oh My Mahjong',name:'Sadie Jane',n:61,img:CDN+'493b593a5cea411ca4a4e1ccebef30e1fda2df27/assets/covers/albums/w800/00-sadie-jane-mahjong-tiles-cover.jpg'},
 'deco-mulberry':{brand:'Bam Bird Boutique',name:'Deco Mulberry',n:76,img:CDN+'24f5e8141638b1bf2548d356d3f99c31db7ca7ce/assets/covers/albums/w800/00-deco-mulberry-mahjong-tiles-cover.jpg'},
 'deco-indigo':{brand:'Bam Bird Boutique',name:'Deco Indigo',n:61,img:CDN+'24f5e8141638b1bf2548d356d3f99c31db7ca7ce/assets/covers/albums/w800/00-deco-indigo-mahjong-tiles-cover.jpg'}};
const col=s=>{const a=A[s];return `<a class="mmcol-card" href="/${s}-mahjong-tile-matches"><img src="${a.img}" alt="${a.brand} ${a.name} mahjong tiles" loading="lazy"><div><b>${a.name}</b><small>${a.brand} · ${a.n} matches</small><span>See the album →</span></div></a>`};
const hub=s=>{const a=A[s];return `<a class="mmalb-c" href="/${s}-mahjong-tile-matches"><img src="${a.img}" alt="${a.brand} ${a.name} mahjong tile matches" loading="lazy"><span><small>${a.brand}</small>${a.name}</span></a>`};
const has=(src,s)=>src.includes(`href="/${s}-mahjong-tile-matches"`);
function colorPage(src,slugs){let add=slugs.filter(s=>!has(src,s)).map(col).join('');if(!add)return {src,note:'nothing to add'};
 const k='<div class="mmcol-grid">';const i=src.indexOf(k);if(i<0)throw 'no mmcol-grid';return {src:src.slice(0,i+k.length)+add+src.slice(i+k.length),note:'added '+slugs.filter(s=>!has(src,s)).join(',')}}
function hubPage(src){let notes=[];
 // latest: Sadie Jane first
 const k='<div class="mmalb-latest">';const i=src.indexOf(k);if(i<0)throw 'no latest';const g=src.indexOf('<div class="mmalb-g">',i)+'<div class="mmalb-g">'.length;
 const latestEnd=src.indexOf('</div>',g);
 if(!src.slice(g,latestEnd).includes('href="/sadie-jane-mahjong-tile-matches"')){src=src.slice(0,g)+hub('sadie-jane')+src.slice(g);notes.push('latest+sadie')}
 // rainbow grid: Sadie Jane at the end of the Pink group (before the Red heading)
 const pr=src.indexOf('<h3 class="mmalb-ch" id="color-red">');if(pr<0)throw 'no red heading';
 const pinkStart=src.lastIndexOf('id="color-pink"',pr);
 if(!src.slice(pinkStart,pr).includes('href="/sadie-jane-mahjong-tile-matches"')){const e=src.lastIndexOf('</div>',pr);src=src.slice(0,e)+hub('sadie-jane')+src.slice(e);notes.push('pink+sadie')}
 return {src,note:notes.join(' ')||'nothing'}}
return {colorPage,hubPage,A};})();
