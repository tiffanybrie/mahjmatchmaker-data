const fs=require('fs'),{execSync}=require('child_process');
const src=fs.readFileSync('site/livepatch/verified-merge-dec03/swap.js','utf8');
const sm=execSync("curl -s -A 'Mozilla/5.0' https://www.mahjmatchmaker.com/sitemap.xml").toString();
const slugs=[...sm.matchAll(/<loc>https:\/\/www\.mahjmatchmaker\.com\/([^<]*discount-code)<\/loc>/g)].map(m=>m[1]);
const out=[];
for(const slug of slugs){
  let h; try{h=execSync(`curl -s -A 'Mozilla/5.0' https://www.mahjmatchmaker.com/${slug}`,{maxBuffer:5e7}).toString();}catch(e){out.push({slug,err:'fetch'});continue;}
  const top=/<div class="perk perk-top"[^>]*>([\s\S]*?)<a class="btn"/.exec(h);
  const txt=top?top[1].replace(/<[^>]+>/g,' ').replace(/&[a-z#0-9]+;/g,' ').replace(/\s+/g,' ').trim():'';
  let brand=(/<strong>([^<]*?) discount code:<\/strong>/.exec(top?top[1]:'')||[])[1];
  if(!brand){ const m=/off at ([^.<]*?)( checkout)?\./.exec(txt); brand=m?m[1]:null; }
  const q=(/<summary>Is there an? ([^<]*?) discount code\?<\/summary>/.exec(h)||[])[1];
  const offer=(/for ((?:up to )?\d+% off[^,.<]*?)(?:,| at |\.|$)/.exec(txt)||[])[1];
  const date=(/verified (?:<time[^>]*>)?([A-Z][a-z]+ \d+, \d{4})/.exec(top?top[1]:'')||[])[1];
  const desc=(/<meta name="description" content="([^"]*)"/.exec(h)||[])[1];
  let res='n/a';
  if(top&&(brand||q)&&offer){ let doc=h; const view={state:{doc:{toString:()=>doc}},dispatch:({changes})=>{changes.sort((x,y)=>y.from-x.from).forEach(c=>{doc=doc.slice(0,c.from)+c.insert+doc.slice(c.to)})}};
    global.window={};global.document={querySelector:()=>({cmTile:{view}})}; eval(src); res=window.__swap(q||brand,offer,'2026-12-03','December 3, 2026','Dec 3, 2026'); }
  out.push({slug,brand:q||brand,boxBrand:brand,offer,date,top:!!top,dry:String(res).replace(/^\d+ \d+ /,''),desc_has_verified:/verified/i.test(desc||''),desc});
}
fs.writeFileSync('site/livepatch/verified-merge-dec03/pages.json',JSON.stringify(out,null,1));
for(const r of out) console.log([r.slug.replace('-discount-code',''),r.brand,r.offer,r.date||'-',r.top?'top':'NO-TOP',r.dry,r.desc_has_verified?'descV':'desc-'].join(' | '));
