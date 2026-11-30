// Nov 30 2026 (Tiffany 12:27-12:35pm): holiday gift angle + B&B racks, OMM Olive bag, Beaumont, Lily, Osler match. Run in the Squarespace code-block editor.
(()=>{
const v=document.querySelector('.cm-editor .cm-content').cmTile.view; let s=v.state.doc.toString(); const log=[];
const OMM='target="_blank" rel="sponsored noopener"';
const after=(anchor,ins,label)=>{const n=s.split(anchor).length-1; if(n!==1) throw new Error(label+': anchor found '+n+'x'); s=s.replace(anchor,()=>anchor+ins); log.push(label);};
const afterNextLi=(start,ins,label)=>{const i=s.indexOf(start); if(i<0||s.indexOf(start,i+1)>=0) throw new Error(label+': start not unique'); const j=s.indexOf('</li>',i)+5; s=s.slice(0,j)+ins+s.slice(j); log.push(label);};
const fig=(href,img,alt,cap,ext=true)=>`<figure class="mmart-fig"><a href="${href}"${ext?' '+OMM:''}><img src="${img}" alt="${alt}" loading="lazy"></a><figcaption>${cap}</figcaption></figure>`;
const BBN='https://birdandbamboo.com/products/20-inch-wooden-mahjong-rack-pusher-set-w-rack-bag?variant=46772184023192&amp;sca_ref=10077785.SRjgzyw39OU7C';
const BBG='https://birdandbamboo.com/products/20-inch-wooden-mahjong-rack-pusher-set-w-rack-bag?variant=47519527469208&amp;sca_ref=10077785.SRjgzyw39OU7C';
const BBNI='https://cdn.shopify.com/s/files/1/0668/7293/4552/files/4_a69512d2-3576-4ad5-b856-ee0b58522770.png?crop=region&amp;crop_left=52&amp;crop_top=695&amp;crop_width=375&amp;crop_height=375';
const BBGI='https://cdn.shopify.com/s/files/1/0668/7293/4552/files/5_a33541e2-5085-45cb-b0f9-32c44ae60a72.png?crop=region&amp;crop_left=60&amp;crop_top=715&amp;crop_width=360&amp;crop_height=360';
const BEA='https://www.ohmymahjong.com/products/beaumont-mahjong-tiles', LIL='https://www.ohmymahjong.com/products/lily-mat-in-tube', OLV='https://www.ohmymahjong.com/products/olive-tile-storage-bag';
const CDN='https://cdn.shopify.com/s/files/1/0680/9639/3500/files/';
// tiles: Beaumont
after('<figcaption>Osler</figcaption></figure>', fig(BEA,CDN+'beaumont-mahjong-tiles-8492408.jpg?width=700','Oh My Mahjong Beaumont mahjong tiles','Beaumont'),'tiles fig');
afterNextLi('<strong>Oh My Mahjong Osler</strong>', `<li><a href="${BEA}" ${OMM}><strong>Oh My Mahjong Beaumont</strong></a>: tortoise-inspired faces with navy, green and gold layers. New this fall, and made to pair with the Lily mat below.</li>`,'tiles li');
// matches: Osler + Palomino
after('Heritage + Dapper 2</figcaption></figure>', fig('/osler-mahjong-tile-matches','https://cdn.jsdelivr.net/gh/tiffanybrie/mahjmatchmaker-data@58df9b07db0970cd171132cd6763085f10f657ce/assets/cards/logofix-v2/osler-mahjong-tiles-oh-my-mahjong-palomino-mat-v2.jpg','Oh My Mahjong Osler mahjong tiles with Oh My Mahjong Palomino mahjong mat','Osler + Palomino',false),'matches fig');
// mats: Lily
after('<figcaption>Oh My Mahjong Isla</figcaption></figure>', fig(LIL,CDN+'beaumont-ultimate-starter-kit-6430028.jpg?width=700','Oh My Mahjong Lily mahjong mat','Oh My Mahjong Lily'),'mats fig');
afterNextLi('>Oh My Mahjong Isla</a></strong>', `<li><strong><a href="${LIL}" ${OMM}>Oh My Mahjong Lily</a></strong>: herons and water lilies framed in green and navy. Made to go with the new Beaumont tiles.</li>`,'mats li');
// racks: Bird & Bamboo Dark Navy + Forest Green
after('Bam Bird Boutique Walnut</figcaption></figure>', fig(BBN,BBNI,'Bird & Bamboo Dark Navy wooden mahjong racks','Bird &amp; Bamboo Dark Navy')+fig(BBG,BBGI,'Bird & Bamboo Forest Green wooden mahjong racks','Bird &amp; Bamboo Forest Green'),'racks figs');
afterNextLi('Bam Bird Boutique Walnut</a></strong>', `<li><strong><a href="${BBN}" ${OMM}>Bird &amp; Bamboo Dark Navy</a></strong>: hand-painted 20” wooden racks with matching pushers and a rack bag, in a deep navy that works with Smith, Osler and Isla.</li><li><strong><a href="${BBG}" ${OMM}>Bird &amp; Bamboo Forest Green</a></strong>: the same racks in a rich forest green, great with Hunt Club, Duck Camp and Drake. Each set is made to order, so allow about 7–9 business days before it ships.</li>`,'racks li');
// storage: Olive bag
after('<figcaption>Oh My Mahjong Cognac Tile Bag</figcaption></figure>', fig(OLV,CDN+'olive-tile-storage-bag-6950695.jpg?width=700','Oh My Mahjong Olive Tile Storage Bag','Olive Tile Bag'),'storage fig');
afterNextLi('Cognac Tile Storage Bag</strong></a>', `<li><a href="${OLV}" ${OMM}><strong>Oh My Mahjong Olive Tile Storage Bag</strong></a>: the same structured tile bag in a deep olive, with a clear window to see the set inside.</li>`,'storage li');
// gift ideas: holiday first
const g0=s.indexOf('<h2>Mahjong gift ideas for men</h2>'), g1=s.indexOf('<h2>Mahjong storage'); if(g0<0||g1<0) throw new Error('gift section');
const gift=`<h2>Mahjong gift ideas for men</h2><p>Shopping for the guy who has everything? If he plays mahjong (or his wife does), these are gifts he’ll actually use. Here’s what I’d pick at every price, plus ideas for Father’s Day and birthdays.</p><ul><li><strong>Christmas gifts under $100:</strong> a new mat like the <a href="${LIL}" ${OMM}>Oh My Mahjong Lily</a> ($90) or a structured tile bag like the <a href="${OLV}" ${OMM}>Olive Tile Storage Bag</a> ($80).</li><li><strong>Christmas gifts $100 to $200:</strong> a set of wooden racks, like <a href="${BBN}" ${OMM}>Bird &amp; Bamboo</a> in Dark Navy or Forest Green ($135 for four racks, pushers and a rack bag).</li><li><strong>The big gift:</strong> a full setup (tiles, mat and racks) makes a big impression under the tree. Smith, Drake or the new Beaumont with a matching mat is a gift he’ll keep for years.</li><li><strong>Father’s Day:</strong> a tile set plus a matching mat is a gift he’ll actually use. For an outdoorsy dad, the Hunt Club and Duck Camp combo is a fun way to go all in on a theme.</li><li><strong>Birthdays:</strong> a leather or plaid mat, like Cognac or Dapper, or a canvas and leather tote is an easy upgrade for the guy who already plays.</li><li><strong>New players:</strong> pair a classic set with a simple mat and invite him to game night.</li></ul><p><strong>Order early for Christmas.</strong> Most of these brands are small shops, and some make items to order, so check each shop’s holiday shipping cutoff. Code MAHJMATCH saves 10% at most of them.</p>`;
s=s.slice(0,g0)+gift+s.slice(g1); log.push('gift section');
// FAQ (visible + schema)
const fq='What’s a good mahjong gift for a man who has everything?';
const fa='Something that upgrades the game he already plays: a handsome mat like the Oh My Mahjong Lily or Cognac, wooden racks from Bird &amp; Bamboo in Dark Navy or Forest Green, or a structured tile bag like the Oh My Mahjong Olive Tile Storage Bag. For the big gift, a full set like Smith or the new Beaumont with a matching mat.';
const h3='<h3>Is there a discount code for these mahjong sets?</h3>'; if(s.split(h3).length!==2) throw new Error('faq anchor');
s=s.replace(h3,()=>`<h3>${fq}</h3><p>${fa}</p>\n`+h3); log.push('faq visible');
const ldq='{"@type": "Question", "name": "Is there a discount code for these mahjong sets?"'; if(s.split(ldq).length!==2) throw new Error('ld anchor');
s=s.replace(ldq,()=>JSON.stringify({"@type":"Question","name":fq,"acceptedAnswer":{"@type":"Answer","text":fa.replace(/&amp;/g,'&')}}).replace(/":/g,'": ').replace(/,"/g,', "')+', '+ldq); log.push('faq schema');
const before=v.state.doc.length; window._before=v.state.doc.toString();
v.dispatch({changes:{from:0,to:before,insert:s}});
return JSON.stringify({log,before,after:v.state.doc.length});
})()
