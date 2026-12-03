/* 5案共通の「コックピット本文＋再生の仕組み」。各案は window.Bar.html() でバーの中身だけ持つ。
   音はダミー（時計だけ進める）。本実装では <audio> の currentTime/playbackRate に差し替える */
(()=>{const D=EP,S={t:0,play:false,rate:1,popi:[...D.popi]},RATES=[1,1.25,1.5,2,.75];
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const fmt=t=>{t=Math.max(0,Math.floor(t));return Math.floor(t/60)+':'+String(t%60).padStart(2,'0')};
const chAt=t=>{let i=0;D.ch.forEach((c,k)=>{if(c.t<=t)i=k});return i};
const pct=t=>(t/D.dur*100).toFixed(3)+'%';
const svg=d=>`<svg viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`;
window.I={
 pp:svg('<path class="i-pl" d="M7 4.5v15l12.5-7.5z"/><path class="i-pa" d="M6 4.5h4.2v15H6zM13.8 4.5H18v15h-4.2z"/>'),
 prev:svg('<path d="M5 5h2.4v14H5zM19 5v14L8.6 12z"/>'),next:svg('<path d="M16.6 5H19v14h-2.4zM5 5v14l10.4-7z"/>'),
 b15:svg('<path d="M12 4V1L7 5l5 4V6a6 6 0 1 1-6 6H4a8 8 0 1 0 8-8z"/><text x="12" y="15.6" font-size="7.4" font-weight="700" text-anchor="middle" font-family="Inter Tight">15</text>'),
 f15:svg('<path d="M12 4V1l5 4-5 4V6a6 6 0 1 0 6 6h2a8 8 0 1 1-8-8z"/><text x="12" y="15.6" font-size="7.4" font-weight="700" text-anchor="middle" font-family="Inter Tight">15</text>'),
 flag:svg('<path d="M5 3h2v18H5zM8 4h11l-2.5 4L19 12H8z"/>')};
document.title=`再生バー案${PAGE.no} ${PAGE.name}`;
const paraHtml=(p,ci,pi)=>{const end=(D.ch[ci].p[pi+1]||[])[0]??(D.ch[ci+1]||{t:D.dur}).t;
 const pp=S.popi.filter(x=>x>=p[0]&&x<end).map(x=>`<span class="popi">ポピ ${fmt(x)}</span>`).join('');
 return `<div class="para" data-t="${p[0]}" data-e="${end}"><p data-go="${p[0]}">${pp}${p[1]}</p><div class="src">元の書き起こし ${fmt(p[0])}–${fmt(end)}</div></div>`};
const mainHtml=()=>`<span class="flag">校閲中</span><h1 class="hl"><span>${D.title}</span></h1>
 <div class="meta"><span><b>${D.show} ${D.no}</b></span><span>${D.date}</span><span>長さ <b>${fmt(D.dur)}</b></span><span>ポピ <b id="pc">${S.popi.length}</b> か所</span></div>
 <div class="toc">${D.ch.map((c,i)=>`<button data-go="${c.t}" data-c="${i}"><i>${fmt(c.t)}</i><b>${c.title}</b></button>`).join('')}</div>
 ${D.ch.map((c,ci)=>`<section class="chap" data-c="${ci}"><button class="chap-t" data-go="${c.t}">${fmt(c.t)}</button><div><h4 data-go="${c.t}">${c.title}<small>${ci+1}/${D.ch.length}</small></h4>${c.p.map((p,pi)=>paraHtml(p,ci,pi)).join('')}</div></section>`).join('')}`;
document.body.insertAdjacentHTML('afterbegin',`<header class="nav"><div class="logo">公開待ち</div><nav class="shows"><span class="tab on">素人AIラジオ 1</span><span class="tab">みんらじ 2</span><span class="tab">メンタルよわよわ 1</span><span class="tab">アキバなう 0</span></nav></header>
<div class="wrap"><main id="main">${mainHtml()}</main><aside class="side">
 <div class="box"><div class="k">この案の試し方<span>再生バー案${PAGE.no}</span></div><dl class="how">${PAGE.how.map(([k,v])=>`<dt>${k}</dt><dd>${v}</dd>`).join('')}</dl></div>
 <div class="box"><div class="k">検品<span>自動</span></div><div class="qc"><span>音量</span><b>-16.2 LUFS</b></div><div class="qc"><span>ピーク</span><b>-1.4 dBTP</b></div><div class="qc"><span>無音</span><b>4.8 秒</b></div></div>
</aside></div><div class="pbar" id="bar">${Bar.html()}</div><div class="toast" id="toast"></div>`);
const bar=$('#bar'),setH=()=>document.documentElement.style.setProperty('--barh',(bar.offsetHeight+(PAGE.gap||0))+'px');setH();addEventListener('resize',setH);
const marks=()=>{$$('[data-ticks]').forEach(e=>e.innerHTML=D.ch.slice(1).map(c=>`<i class="ct" style="left:${pct(c.t)}"></i>`).join(''));
 $$('[data-popis]').forEach(e=>e.innerHTML=S.popi.map(x=>`<i class="pp" style="left:${pct(x)}"></i>`).join(''));
 $$('[data-segs]').forEach(e=>e.innerHTML=D.ch.map((c,i)=>`<i class="sg" data-c="${i}" style="left:${pct(c.t)};width:${pct((D.ch[i+1]||{t:D.dur}).t-c.t)}"><span>${i+1}</span></i>`).join(''))};
marks();
let lastC=-1,lastP=null;
function upd(){const c=chAt(S.t);
 $$('[data-v=cur]').forEach(e=>e.textContent=fmt(S.t));$$('[data-v=dur]').forEach(e=>e.textContent=fmt(D.dur));
 $$('[data-v=ch]').forEach(e=>e.textContent=D.ch[c].title);$$('[data-v=chno]').forEach(e=>e.textContent=`${c+1}/${D.ch.length}`);
 $$('[data-v=rate]').forEach(e=>e.textContent=S.rate+'×');
 $$('[data-fill]').forEach(e=>e.style.width=pct(S.t));$$('[data-thumb]').forEach(e=>e.style.left=pct(S.t));
 $$('[data-a=play]').forEach(e=>{e.classList.toggle('is-play',S.play);e.setAttribute('aria-label',S.play?'一時停止':'再生')});
 bar.classList.toggle('playing',S.play);
 if(c!==lastC){lastC=c;$$('.chap').forEach(e=>e.classList.toggle('now',+e.dataset.c===c));$$('.toc button,[data-segs] .sg').forEach(e=>e.classList.toggle('on',+e.dataset.c===c))}
 const p=$$('.para').find(e=>S.t>=+e.dataset.t&&S.t<+e.dataset.e);if(p!==lastP){lastP&&lastP.classList.remove('now');p&&p.classList.add('now');lastP=p}
 Bar.update&&Bar.update(S,c)}
const seek=t=>{S.t=Math.min(Math.max(0,t),D.dur);upd()};
const toast=m=>{const e=$('#toast');e.textContent=m;e.classList.add('on');clearTimeout(e._t);e._t=setTimeout(()=>e.classList.remove('on'),2200)};
const act={play:()=>{if(S.t>=D.dur)S.t=0;S.play=!S.play;upd()},
 prev:()=>{const c=chAt(S.t);seek(S.t-D.ch[c].t>3||c===0?D.ch[c].t:D.ch[c-1].t)},next:()=>{const c=chAt(S.t);c<D.ch.length-1&&seek(D.ch[c+1].t)},
 b15:()=>seek(S.t-15),f15:()=>seek(S.t+15),
 rate:()=>{S.rate=RATES[(RATES.indexOf(S.rate)+1)%RATES.length];upd();toast(`再生速度 ${S.rate}×`)},
 popi:()=>{const t=Math.round(S.t);if(S.popi.includes(t))return;S.popi.push(t);S.popi.sort((a,b)=>a-b);$('#main').innerHTML=mainHtml();lastC=-1;lastP=null;marks();upd();toast(`ポピを ${fmt(t)} に入れました（仮・保存されません）`)}};
window.PB={S,act,seek};
document.addEventListener('click',e=>{const a=e.target.closest('[data-a]');if(a&&act[a.dataset.a])return act[a.dataset.a]();
 const g=e.target.closest('[data-go]');if(g){seek(+g.dataset.go);if(!S.play)act.play()}});
document.addEventListener('pointerdown',e=>{const sk=e.target.closest('[data-seek]');if(!sk)return;e.preventDefault();sk.setPointerCapture(e.pointerId);sk.classList.add('drag');
 const mv=ev=>{const r=sk.getBoundingClientRect();seek((ev.clientX-r.left)/r.width*D.dur)};mv(e);
 const up=()=>{sk.classList.remove('drag');sk.removeEventListener('pointermove',mv);sk.removeEventListener('pointerup',up)};
 sk.addEventListener('pointermove',mv);sk.addEventListener('pointerup',up)});
document.addEventListener('keydown',e=>{if(e.target.matches('input,textarea'))return;
 if(e.code==='Space'){e.preventDefault();act.play()}else if(e.key==='ArrowLeft')act.b15();else if(e.key==='ArrowRight')act.f15();else if(e.key==='p')act.popi()});
let last=performance.now();(function loop(now){const dt=(now-last)/1000;last=now;if(S.play){S.t+=dt*S.rate;if(S.t>=D.dur){S.t=D.dur;S.play=false}upd()}requestAnimationFrame(loop)})(last);
if(location.search.includes('demo')){S.t=1062;upd();const p=$('.para.now');p&&scrollTo(0,p.getBoundingClientRect().top+scrollY-300);
 $$('[data-a=play]').forEach(e=>e.classList.add('is-play'));bar.classList.add('playing')}else upd();
})();
