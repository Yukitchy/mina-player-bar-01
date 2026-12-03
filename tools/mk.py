# 5案のページを書き出す。python3 tools/mk.py
import os
U='https://yukitchy.github.io/mina-player-bar-01/'
A={}
# ---------------------------------------------------------------- 案1 細線バー
A[1]=dict(name='最小限の細バー',barh=None,how=[['再生','左の黒丸。<kbd>Space</kbd> でも同じ'],['移動','バー上端の細い線を押す・引く。乗せると太くなる'],['表示','今の章名と時刻だけ。ほかは置かない']],
css='''
.pbar{left:0;right:0;bottom:0;background:var(--bg);border-top:1px solid var(--sm)}
.b1{display:flex;align-items:center;gap:16px;max-width:1400px;margin:0 auto;height:52px;padding:0 32px}
.sk1{position:absolute;left:0;right:0;top:-9px;height:18px}
.sk1 .tr{position:absolute;left:0;right:0;top:8px;height:2px;background:var(--sm);transition:.15s}
.sk1 [data-fill]{position:absolute;left:0;top:8px;height:2px;background:var(--ink);transition:height .15s,top .15s}
.sk1 [data-thumb]{position:absolute;top:9px;width:12px;height:12px;margin:-6px 0 0 -6px;border-radius:50%;background:var(--ink);opacity:0;transition:.15s}
.sk1:hover .tr,.sk1.drag .tr,.sk1:hover [data-fill],.sk1.drag [data-fill]{top:6px;height:6px}.sk1:hover [data-thumb],.sk1.drag [data-thumb]{opacity:1}
.pl1{flex:none;width:34px;height:34px;border-radius:50%;background:var(--ink);color:#fff;display:grid;place-items:center;font-size:14px}.pl1:hover{background:var(--g)}
.t1{flex:none;font-size:13px;color:var(--gr)}.t1 b{color:var(--ink);font-weight:600}
.c1{font-size:14px;font-weight:700;color:var(--ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.n1{margin-left:auto;flex:none;font-size:12px;color:var(--gr)}
@media(max-width:760px){.b1{padding:0 14px;gap:12px}.n1{display:none}}
''',
html='''<div class="sk1" data-seek aria-label="再生位置"><div class="tr"></div><div data-fill></div><div data-thumb></div></div>
<div class="b1"><button class="pl1" data-a="play">${I.pp}</button><span class="t1"><b data-v="cur"></b> / <span data-v="dur"></span></span><span class="c1" data-v="ch"></span><span class="n1">章 <span data-v="chno"></span></span></div>''')
# ---------------------------------------------------------------- 案2 ゲラ紙
A[2]=dict(name='校閲ゲラに寄せた紙の帯',how=[['再生','黒い四角。左右の ◀ ▶ で前後の章へ'],['移動','目盛り帯を押す・引く。1〜7が章の頭、緑の針が今'],['速度','右端の「1×」を押すたびに 1→1.25→1.5→2→0.75']],
css='''
.pbar{left:0;right:0;bottom:0;background:#fff;border-top:2px solid var(--ink)}
.b2{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:24px;align-items:center;max-width:1400px;margin:0 auto;padding:12px 32px 14px}
.tp2{display:flex;border:1px solid var(--ink)}
.tp2 button{width:40px;height:40px;display:grid;place-items:center;font-size:15px}.tp2 button+button{border-left:1px solid var(--ink)}
.tp2 button:hover{background:var(--bg)}.tp2 [data-a=play]{background:var(--ink);color:#fff;width:48px;font-size:17px}.tp2 [data-a=play]:hover{background:var(--g)}
.hd2{display:flex;align-items:baseline;gap:12px;font-size:13px;margin-bottom:4px}
.hd2 .no{font:700 12px "Inter Tight";border:1px solid var(--ink);padding:0 5px;line-height:18px}
.hd2 .c{font-weight:700;color:var(--ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hd2 .tm{margin-left:auto;flex:none;color:var(--gr)}.hd2 .tm b{color:var(--ink)}
.sk2{height:22px}
.sk2 [data-segs]{position:absolute;inset:0}
.sk2 .sg{position:absolute;top:0;bottom:0;border-left:1px solid var(--ink);font:600 12px/1 "Inter Tight";color:var(--gr)}
.sk2 .sg span{position:absolute;left:3px;top:1px}.sk2 .sg.on span{color:var(--ink)}
.sk2 .base{position:absolute;left:0;right:0;bottom:0;height:1px;background:var(--ink)}
.sk2 [data-fill]{position:absolute;left:0;bottom:0;height:5px;background:repeating-linear-gradient(90deg,var(--ink) 0 1px,transparent 1px 4px)}
.sk2 [data-popis] .pp{bottom:1px;width:2px;height:12px;background:var(--g)}
.sk2 [data-thumb]{position:absolute;top:-4px;bottom:0;width:2px;margin-left:-1px;background:var(--g)}
.sk2 [data-thumb]::before{content:"";position:absolute;left:2px;top:0;width:9px;height:7px;background:var(--g)}
.rt2{font:700 14px "Inter Tight";border:1px solid var(--ink);height:40px;min-width:56px;padding:0 10px}.rt2:hover{background:var(--ink);color:#fff}
@media(max-width:760px){.b2{grid-template-columns:auto 1fr;gap:10px 12px;padding:10px 14px 12px}.b2>div:nth-child(2){grid-column:1/-1;order:-1}.rt2{justify-self:end}.tp2 button{width:44px;height:44px}}
''',
html='''<div class="b2"><div class="tp2"><button data-a="prev" aria-label="前の章へ">${I.prev}</button><button data-a="play">${I.pp}</button><button data-a="next" aria-label="次の章へ">${I.next}</button></div>
<div><div class="hd2"><span class="no">章 <span data-v="chno"></span></span><span class="c" data-v="ch"></span><span class="tm"><b data-v="cur"></b> / <span data-v="dur"></span></span></div>
<div class="sk2" data-seek aria-label="再生位置"><div data-segs></div><div class="base"></div><div data-fill></div><div data-popis></div><div data-thumb></div></div></div>
<button class="rt2" data-a="rate" aria-label="再生速度"><span data-v="rate"></span></button></div>''')
# ---------------------------------------------------------------- 案3 リッチ
A[3]=dict(name='章とポピまで載せたリッチ型',how=[['移動','上の章の帯を押す・引く。緑の旗がポピ'],['章','両端の ⏮ ⏭ で前後の章。±15秒もある'],['ポピ','右の「⚑ ここにポピ」か <kbd>P</kbd>。今の位置に入る（仮）']],
css='''
.pbar{left:0;right:0;bottom:0;background:#fff;border-top:2px solid var(--ink);box-shadow:0 -8px 24px #0000000d}
.b3{max-width:1400px;margin:0 auto;padding:10px 32px 12px}
.sk3{height:34px;margin-top:10px}
.sk3 [data-segs]{position:absolute;inset:0}
.sk3 .sg{position:absolute;top:0;bottom:0;background:var(--bg);border-right:2px solid #fff;font:700 12px/34px "Inter Tight";color:var(--gr)}
.sk3 .sg span{padding-left:8px}.sk3 .sg.on{background:var(--gl);color:var(--g)}
.sk3 [data-fill]{position:absolute;left:0;bottom:0;height:4px;background:var(--ink)}
.sk3 [data-popis] .pp{top:-10px;width:0;height:44px;border-left:2px solid var(--g)}
.sk3 [data-popis] .pp::after{content:"";position:absolute;left:0;top:0;border:5px solid transparent;border-left:8px solid var(--g);border-right:0}
.sk3 [data-thumb]{position:absolute;top:-4px;bottom:-4px;width:3px;margin-left:-1.5px;background:var(--ink)}
.sk3:hover [data-thumb],.sk3.drag [data-thumb]{width:5px;margin-left:-2.5px}
.r3{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);gap:24px;align-items:center;margin-top:10px}
.ch3{display:flex;flex-direction:column;line-height:1.45}
.ch3 b{font-size:15px;color:var(--ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.ch3 b i{font-style:normal;color:var(--g);margin-right:8px}
.ch3 small{font-size:12px;color:var(--gr);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tp3{display:flex;align-items:center;gap:6px}
.tp3 button{width:40px;height:40px;display:grid;place-items:center;font-size:18px;color:var(--ink)}.tp3 button:hover{color:var(--g)}
.tp3 [data-a=play]{width:48px;height:48px;border-radius:50%;background:var(--ink);color:#fff;font-size:18px;margin:0 6px}.tp3 [data-a=play]:hover{background:var(--g);color:#fff}
.rr3{display:flex;align-items:center;gap:10px;justify-content:flex-end}
.tm3{font-size:13px;color:var(--gr);white-space:nowrap}.tm3 b{color:var(--ink);font-size:15px}
.rt3{height:36px;padding:0 10px;border:1px solid var(--sm);font:700 13px "Inter Tight"}.rt3:hover{border-color:var(--ink)}
.pp3{height:36px;padding:0 14px;background:var(--g);color:#fff;font-weight:700;font-size:14px;display:flex;align-items:center;gap:6px;white-space:nowrap}.pp3:hover{background:#2f5516}.pp3 svg{font-size:14px}
.pp3 kbd{font:600 12px "Inter Tight";border:1px solid #ffffff80;padding:0 4px;border-radius:3px}
@media(max-width:1100px){.ch3 small{display:none}}
@media(max-width:760px){.b3{padding:8px 14px 10px}.r3{grid-template-columns:1fr auto;gap:8px 10px}.ch3{grid-column:1/-1;order:-1}.tp3{gap:0}.tp3 [data-a=b15],.tp3 [data-a=f15]{display:none}.pp3 kbd,.tm3 span{display:none}.pp3{padding:0 10px}}
''',
html='''<div class="b3"><div class="r3"><div class="ch3"><b><i data-v="chno"></i><span data-v="ch"></span></b><small>次の章: <span data-v="nx"></span></small></div>
<div class="tp3"><button data-a="prev" aria-label="前の章へ">${I.prev}</button><button data-a="b15" aria-label="15秒戻る">${I.b15}</button><button data-a="play">${I.pp}</button><button data-a="f15" aria-label="15秒進む">${I.f15}</button><button data-a="next" aria-label="次の章へ">${I.next}</button></div>
<div class="rr3"><span class="tm3"><b data-v="cur"></b><span> / </span><span data-v="dur"></span></span><button class="rt3" data-a="rate" aria-label="再生速度"><span data-v="rate"></span></button><button class="pp3" data-a="popi">${I.flag}ここにポピ <kbd>P</kbd></button></div></div>
<div class="sk3" data-seek aria-label="再生位置"><div data-segs></div><div data-fill></div><div data-popis></div><div data-thumb></div></div></div>''',
upd="Bar.update=(S,c)=>{const n=EP.ch[c+1];document.querySelectorAll('[data-v=nx]').forEach(e=>e.textContent=n?n.title:'（最後の章）')};")
# ---------------------------------------------------------------- 案4 操作優先
A[4]=dict(name='再生ボタン大きめの操作優先型',gap=0,how=[['再生','72pxの丸。バーから上にはみ出して置いた'],['章','「前の章」「次の章」は文字つき56px角'],['移動','12pxの太い線と24pxのつまみ。どこを押しても効く']],
css='''
.pbar{left:0;right:0;bottom:0;background:var(--bg);border-top:2px solid var(--ink)}
.b4{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:28px;align-items:center;max-width:1400px;margin:0 auto;padding:12px 32px 14px}
.tp4{display:flex;align-items:center;gap:8px}
.big4{width:72px;height:72px;margin-top:-30px;border-radius:50%;background:var(--ink);color:#fff;display:grid;place-items:center;font-size:30px;border:4px solid var(--bg);box-sizing:content-box}
.big4:hover{background:var(--g)}.playing .big4{background:var(--g)}
.sq4{width:56px;height:56px;border:1.5px solid var(--ink);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;font-size:18px;background:#fff}
.sq4 small{font:700 12px/1 "Noto Sans JP"}.sq4:hover{background:var(--ink);color:#fff}
.mid4 .hd{display:flex;align-items:baseline;gap:14px;margin-bottom:8px}
.mid4 .c{font-size:16px;font-weight:700;color:var(--ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.mid4 .c i{font-style:normal;color:var(--g);margin-right:8px}
.mid4 .tm{margin-left:auto;flex:none;font-size:14px;color:var(--gr)}.mid4 .tm b{font:800 24px/1 "Inter Tight";color:var(--ink)}
.sk4{height:28px}
.sk4 .tr{position:absolute;left:0;right:0;top:8px;height:12px;background:#fff;border:1.5px solid var(--ink)}
.sk4 [data-fill]{position:absolute;left:0;top:8px;height:12px;background:var(--ink)}
.sk4 [data-ticks]{position:absolute;left:0;right:0;top:8px;height:12px;color:var(--bg)}.sk4 [data-ticks] .ct{width:2px}
.sk4 [data-thumb]{position:absolute;top:2px;width:24px;height:24px;margin-left:-12px;border-radius:50%;background:#fff;border:3px solid var(--g)}
.sk4.drag [data-thumb]{transform:scale(1.15)}
.rr4{display:flex;gap:8px}
.w4{height:56px;padding:0 16px;border:1.5px solid var(--ink);font-weight:700;font-size:15px;background:#fff;display:flex;align-items:center;gap:8px;white-space:nowrap}.w4:hover{background:var(--ink);color:#fff}
.w4.g{border-color:var(--g);color:var(--g)}.w4.g:hover{background:var(--g);color:#fff}
@media(max-width:1100px){.w4 .lb{display:none}}
@media(max-width:760px){.b4{grid-template-columns:1fr auto;gap:10px;padding:10px 14px 12px}.mid4{grid-column:1/-1;order:-1}.mid4 .tm b{font-size:18px}
 .big4{width:60px;height:60px;margin-top:0;font-size:24px;border:0}.sq4,.w4{width:48px;height:48px;padding:0;justify-content:center}.w4 .lb{display:none}.sq4 small{display:none}}
''',
html='''<div class="b4"><div class="tp4"><button class="sq4" data-a="prev">${I.prev}<small>前の章</small></button><button class="big4" data-a="play">${I.pp}</button><button class="sq4" data-a="next">${I.next}<small>次の章</small></button></div>
<div class="mid4"><div class="hd"><span class="c"><i data-v="chno"></i><span data-v="ch"></span></span><span class="tm"><b data-v="cur"></b> / <span data-v="dur"></span></span></div>
<div class="sk4" data-seek aria-label="再生位置"><div class="tr"></div><div data-fill></div><div data-ticks></div><div data-thumb></div></div></div>
<div class="rr4"><button class="w4" data-a="b15" aria-label="15秒戻る">${I.b15}<span class="lb">戻る</span></button><button class="w4" data-a="rate" aria-label="再生速度"><span data-v="rate"></span></button><button class="w4 g" data-a="popi" aria-label="ここにポピ">${I.flag}<span class="lb">ポピ</span></button></div></div>''')
# ---------------------------------------------------------------- 案5 半透明
A[5]=dict(name='本文に溶け込む半透明の浮き帯',gap=20,how=[['見え方','本文の上に浮いた半透明の帯。下の文字が透けて見える'],['移動','帯の中の細い線を押す・引く'],['ポピ','右端の旗か <kbd>P</kbd>。速度は「1×」']],
css='''
.pbar{left:50%;bottom:20px;transform:translateX(-50%);width:min(920px,calc(100% - 28px));border-radius:14px;background:#F7F5F3B8;-webkit-backdrop-filter:blur(16px) saturate(1.4);backdrop-filter:blur(16px) saturate(1.4);border:1px solid #1111111a;box-shadow:0 10px 30px #0000001a,0 1px 0 #ffffff inset}
.b5{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:16px;align-items:center;padding:10px 14px 10px 10px}
.pl5{width:44px;height:44px;border-radius:50%;background:var(--ink);color:#fff;display:grid;place-items:center;font-size:16px}.pl5:hover{background:var(--g)}
.hd5{display:flex;align-items:baseline;gap:10px;font-size:13px}
.hd5 .c{font-weight:700;color:var(--ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.hd5 .tm{margin-left:auto;flex:none;color:var(--gr)}.hd5 .tm b{color:var(--ink);font-weight:600}
.sk5{height:16px;margin-top:2px}
.sk5 .tr{position:absolute;left:0;right:0;top:6px;height:4px;border-radius:2px;background:#1111111f}
.sk5 [data-fill]{position:absolute;left:0;top:6px;height:4px;border-radius:2px;background:var(--ink)}
.sk5 [data-ticks]{position:absolute;left:0;right:0;top:6px;height:4px;color:#F7F5F3}
.sk5 [data-popis] .pp{top:3px;width:4px;height:10px;margin-left:-2px;border-radius:1px;background:var(--g)}
.sk5 [data-thumb]{position:absolute;top:2px;width:12px;height:12px;margin-left:-6px;border-radius:50%;background:var(--ink);box-shadow:0 0 0 3px #F7F5F3}
.rr5{display:flex;gap:2px}
.rr5 button{height:40px;min-width:40px;padding:0 8px;border-radius:8px;display:grid;place-items:center;font:700 13px "Inter Tight";color:var(--ink)}.rr5 button:hover{background:#1111110f}
.rr5 [data-a=popi]{color:var(--g);font-size:17px}
@media(max-width:760px){.pbar{bottom:12px;width:calc(100% - 20px)}.b5{gap:10px}.rr5 [data-a=prev],.rr5 [data-a=next]{display:none}}
''',
html='''<div class="b5"><button class="pl5" data-a="play">${I.pp}</button>
<div><div class="hd5"><span class="c" data-v="ch"></span><span class="tm"><b data-v="cur"></b> / <span data-v="dur"></span></span></div>
<div class="sk5" data-seek aria-label="再生位置"><div class="tr"></div><div data-fill></div><div data-ticks></div><div data-popis></div><div data-thumb></div></div></div>
<div class="rr5"><button data-a="prev" aria-label="前の章へ">${I.prev}</button><button data-a="next" aria-label="次の章へ">${I.next}</button><button data-a="rate" aria-label="再生速度"><span data-v="rate"></span></button><button data-a="popi" aria-label="ここにポピ">${I.flag}</button></div></div>''')

for n,a in A.items():
  os.makedirs(str(n),exist_ok=True)
  how=repr(a['how']).replace("'",'"')
  open(f'{n}/index.html','w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>再生バー案{n} {a['name']}</title>
<meta property="og:title" content="公開待ちコックピット 再生バー案{n}「{a['name']}」"><meta property="og:description" content="章立て表示の本文に重ねた下部固定の再生バー。押して試せる実物モック。">
<meta property="og:type" content="website"><meta property="og:url" content="{U}{n}/"><meta property="og:image" content="{U}shots/{n}-pc.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' fill='%23111'/%3E%3Cpath d='M5 3.5v9l7.5-4.5z' fill='%233F6E1E'/%3E%3C/svg%3E">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;600;700;800&family=Noto+Sans+JP:wght@400;500;700;800;900&display=swap" rel="stylesheet"><link rel="stylesheet" href="../base.css">
<style>{a['css']}</style></head><body>
<script>window.PAGE={{no:{n},name:'{a['name']}',gap:{a.get('gap',0)},how:{how}}};
window.Bar={{html:()=>`{a['html']}`}};{a.get('upd','')}</script>
<script src="../data.js"></script><script src="../player.js"></script></body></html>''')
print('ok')
