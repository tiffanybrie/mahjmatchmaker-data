// Locked code-page template swap (Dec 3). Paste into the Squarespace tab once, then: __swap('Brand','10% off','2026-12-03','December 3, 2026','Dec 3, 2026'[, 'Plain Brand'])
// Works on the open CodeMirror code block. Returns numbers only. 'lowerboxes' = mirrored verified boxes re-dated below the top one (OMM: 2); 'olddates' must be 0. Template goes in div.perk-top (NEVER the lower div.perk).
window.__swap=(brand,offer,iso,long,short,plain,code)=>{ code=code||'MAHJMATCH'; // Dec 8: 7th argument = the page's own code when it is not plain MAHJMATCH (Yellow Mountain: MAHJMATCH10-YMI-2025)
  const strip=t=>t.replace(/,? verified [A-Z][a-z]+\.? \d+, \d{4}/,'').replace(/\s*Verified [A-Z][a-z]+\.? \d+, \d{4}\./,'').replace(/^Yes\. The .*? discount code is [A-Z0-9-]+\.\s*/,'Yes. '); // Dec 8: also drops an old trailing 'Verified <date>.' sentence (Noli June, Maven) so one answer never carries two dates // brand = as written in the page HTML (e.g. 'Middle &amp; Main Mahjong'); plain = same name in plain characters for the FAQ schema (omit when identical)
  plain=plain||brand;
  const c=document.querySelector('.cm-editor .cm-content'); if(!c) return 'no editor';
  const v=c.cmTile.view, d=v.state.doc.toString(), ch=[];
  if(d.split('perk-top').length-1!==1) return 'ABORT perk-top count '+(d.split('perk-top').length-1);
  const a=d.indexOf('>',d.indexOf('perk-top'))+1, b=d.indexOf('<a class="btn"',a);
  if(b<0||b-a>900||d.slice(a,b).indexOf(code)<0) return 'ABORT top box shape '+(b-a);
  const T='\n<p style="margin-bottom:14px">&#10003; <strong>'+brand+' discount code:</strong> <span class="code">'+code+'</span> for '+offer+', verified <time datetime="'+iso+'">'+long+'</time>. A thank-you for Mahj Matchmaker readers.</p>\n';
  ch.push({from:a,to:b,insert:T});
  // Dec 27 2026 (Tiffany 9:53am: the Shop box and a third box mirror the top box 'so the verified date is there regardless of which box Google pulls from'):
  // every LOWER verified box (same sentence, its own <time>) moves to the same day. Pages with one box are untouched by this.
  let lower=0; const lb=/(discount code:<\/strong>[\s\S]{0,200}?verified )<time datetime="\d{4}-\d\d-\d\d">[^<]*<\/time>(?=\. A thank-you for Mahj Matchmaker readers\.)/g; let lm;
  while((lm=lb.exec(d))){ if(lm.index<b) continue; const f=lm.index+lm[1].length; ch.push({from:f,to:lm.index+lm[0].length,insert:'<time datetime="'+iso+'">'+long+'</time>'}); lower++; }
  const lead='Yes. The '+brand+' discount code is '+code+', verified '+short+'. ';
  const fix=old=>lead+old.replace(/^Yes\.\s*/,'').split('Use code '+code+' ').join('Use it ').replace('Code '+code+' saves','It saves');
  const fix2=old=>fix(old).split(brand).join(plain).replace(/"/g,'\\"');
  const m=/<details(?: open)?><summary>Is there an? [^<]*discount code\?<\/summary>\s*<p>([\s\S]*?)<\/p>/.exec(d); // Dec 27: the OMM page keeps its first two answers open
  if(!m||/verified/.test(m[1])&&false) return 'ABORT faq not found';
  const fa=m.index+m[0].lastIndexOf(m[1]); ch.push({from:fa,to:fa+m[1].length,insert:fix(strip(m[1]))});
  const j=/"name":\s*"Is there an? [^"]*discount code\?",\s*"acceptedAnswer":\s*\{\s*"@type":\s*"Answer",\s*"text":\s*"((?:[^"\\]|\\.)*)"/.exec(d);
  if(!j) return 'ABORT faq schema not found';
  const ja=j.index+j[0].length-1-j[1].length; ch.push({from:ja,to:ja+j[1].length,insert:fix2(strip(j[1]))});
  const dm=/"dateModified"\s*:\s*"(\d{4}-\d\d-\d\d)"/.exec(d);
  if(dm){ const p=dm.index+dm[0].lastIndexOf(dm[1]); ch.push({from:p,to:p+10,insert:iso}); }
  else { const f=/"@type":\s*"FAQPage",/.exec(d); if(!f) return 'ABORT FAQPage not found'; ch.push({from:f.index+f[0].length,to:f.index+f[0].length,insert:' "dateModified": "'+iso+'",'}); }
  ch.sort((x,y)=>x.from-y.from); v.dispatch({changes:ch});
  const n=v.state.doc.toString(), k=s=>n.split(s).length-1;
  return [d.length,n.length,'tmpl',k('<strong>'+brand+' discount code:</strong>'),'faqver',k('verified '+short),'dm',k('"'+iso+'"'),'topfirst',n.indexOf(brand+' discount code:</strong>')<n.indexOf('<a class="btn"')?1:0,'lowerboxes',lower,'olddates',(n.match(new RegExp('<time datetime="(?!'+iso+')','g'))||[]).length].join(' ');
};
'ready'
