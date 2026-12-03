// 5案を実ブラウザで押して確かめ、PC/スマホを撮る。使い方: node tools/check.js（:8792 で配信中に）
const {chromium}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');
const U=process.env.U||'http://localhost:8792/';
(async()=>{const b=await chromium.launch({channel:'chrome'});let bad=0;
const ok=(c,m)=>{console.log((c?'✅':'❌')+' '+m);if(!c)bad++};
for(const n of [1,2,3,4,5]){
 for(const [w,h,tag] of [[1440,900,'pc'],[390,844,'sp']]){
  const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:tag==='sp'?2:1});const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.goto(U+n+'/');await p.waitForTimeout(500);const T=()=>p.evaluate(()=>PB.S.t);
  await p.click('#bar [data-a=play]');await p.waitForTimeout(600);ok(await T()>0.3,`案${n}${tag} 再生で時計が進む`);
  await p.click('#bar [data-a=play]');ok(!(await p.evaluate(()=>PB.S.play)),`案${n}${tag} 一時停止`);
  const sk=await p.locator('#bar [data-seek]').boundingBox();await p.mouse.click(sk.x+sk.width/2,sk.y+sk.height/2);
  ok(Math.abs(await T()-1146)<40,`案${n}${tag} シーク中央クリック→${(await T()).toFixed(0)}秒`);
  await p.mouse.move(sk.x+sk.width*.2,sk.y+sk.height/2);await p.mouse.down();await p.mouse.move(sk.x+sk.width*.7,sk.y+sk.height/2,{steps:6});await p.mouse.up();
  ok(Math.abs(await T()-2292*.7)<40,`案${n}${tag} ドラッグ→${(await T()).toFixed(0)}秒`);
  const nx=p.locator('#bar [data-a=next]');if(await nx.count()&&await nx.first().isVisible()){await p.evaluate(()=>PB.seek(100));await nx.first().click();ok(await T()===192,`案${n}${tag} 次の章`)}
  const ch=await p.textContent('#bar [data-v=ch]');ok(ch.length>3,`案${n}${tag} 章名「${ch.slice(0,14)}…」`);
  // 下まで送ってもバーが下に貼り付き、最後の段落を隠さない
  await p.evaluate(()=>scrollTo(0,1e6));await p.waitForTimeout(200);
  const g=await p.evaluate(()=>{const r=document.querySelector('#bar').getBoundingClientRect(),ps=[...document.querySelectorAll('.para')],l=ps[ps.length-1].getBoundingClientRect();
   return {bot:innerHeight-r.bottom,top:r.top,last:l.bottom,ov:document.documentElement.scrollWidth>innerWidth,bh:r.height}});
  ok(g.bot>=0&&g.bot<=24,`案${n}${tag} 最下部でもバーが下に固定（下端との差${g.bot.toFixed(0)}px・高さ${g.bh.toFixed(0)}px）`);
  ok(g.last<=g.top,`案${n}${tag} 最後の段落がバーに隠れない`);ok(!g.ov,`案${n}${tag} 横はみ出しなし`);
  const small=await p.evaluate(()=>[...document.querySelectorAll('#bar *')].filter(e=>e.offsetParent&&e.childNodes.length&&[...e.childNodes].some(c=>c.nodeType===3&&c.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<12).map(e=>e.textContent.trim()));
  ok(!small.length,`案${n}${tag} 12px未満の文字なし ${small.join(',')}`);
  ok(!errs.length,`案${n}${tag} JSエラーなし ${errs.join('|')}`);
  await p.goto(U+n+'/?demo');await p.waitForTimeout(900);await p.mouse.move(2,300);await p.screenshot({path:`shots/${n}-${tag}.png`});await p.close()}}
await b.close();process.exit(bad?1:0)})();
