# 見比べボードを作る。python3 tools/board.py
import html
U='https://yukitchy.github.io/mina-player-bar-01/'
A=[
(1,'最小限の細バー','高さ52px。黒丸の再生ボタン、時刻、今の章名だけを置く。シークはバー上端の2pxの線で、マウスを乗せると6pxに太くなる。',['情報量','再生・時刻・章名のみ。前後の章・速度・ポピは置かない'],'本文をいちばん広く読める。操作はクリックとキーで足りる人向け'),
(2,'校閲ゲラに寄せた紙の帯','白い紙に黒の罫線2px。左に「前の章／再生／次の章」の3連ボタン、中央は章番号つきの目盛り帯、右に速度。色は今の位置を指す緑の針とポピの印だけ。',['情報量','章番号の目盛り・前後の章・速度。ポピは印だけ'],'案9の本文といちばん地続きに見える'),
(3,'章とポピまで載せたリッチ型','2段構成。上段に今の章名と次の章名、5つの再生操作、速度、「⚑ ここにポピ」。下段は章ごとに区切った帯のシークで、緑の旗がポピの位置。',['情報量','全部入り。±15秒、次の章名、ポピ追加ボタン（仮）'],'聴きながらポピを打つ作業までバーで完結する'),
(4,'再生ボタン大きめの操作優先型','72pxの再生ボタンをバーの上にはみ出させて置き、再生中は緑に変わる。「前の章／次の章」は文字つき56px角、シークは12pxの太い線と24pxのつまみ。',['情報量','前後の章・15秒戻る・速度・ポピ。どれも56pxの的'],'押し間違いが起きにくい。スマホで指で触る時も強い'),
(5,'本文に溶け込む半透明の浮き帯','画面の下から20px浮かせた角丸の帯。背景は半透明＋ぼかしで、後ろの本文が透けて見える。シークは帯の中の4pxの線で、章の切れ目とポピを刻む。',['情報量','前後の章・速度・ポピを小さなボタンで右端に'],'バーの存在感がいちばん弱い。本文が主役のまま'),
]
E=html.escape
cards=''.join(f'''<article><div class="tx"><div class="h"><b>{n}</b><h2>{E(t)}</h2></div><p>{E(d)}</p>
<dl><dt>{k}</dt><dd>{E(v)}</dd></dl><p class="u">向き: {E(u)}</p>
<a class="op" href="{n}/" target="_blank" rel="noopener">案{n}を押して試す →</a></div>
<div class="im"><a class="pc" href="{n}/" target="_blank" rel="noopener"><img src="shots/{n}-pc.jpg" alt="再生バー案{n} PC表示" loading="lazy"></a><a class="sp" href="{n}/" target="_blank" rel="noopener"><img src="shots/{n}-sp.jpg" alt="再生バー案{n} スマホ表示" loading="lazy"></a></div></article>''' for n,t,d,(k,v),u in A)
open('index.html','w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>下部固定の再生バー5案 | 見比べボード</title>
<meta property="og:title" content="公開待ちコックピット 下部固定の再生バー5案"><meta property="og:description" content="章立て表示の本文に重ねた実物モックで、再生バーの見た目と情報量を5通り比べる。">
<meta property="og:type" content="website"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}shots/3-pc.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' fill='%23111'/%3E%3Cpath d='M5 3.5v9l7.5-4.5z' fill='%233F6E1E'/%3E%3C/svg%3E">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box}}body{{margin:0;background:#F3F1EC;color:#151413;font:15px/1.7 "Noto Sans JP",sans-serif}}
.w{{max-width:1360px;margin:0 auto;padding:0 20px}}
header{{display:grid;grid-template-columns:150px 1fr;gap:26px;align-items:end;padding:30px 0 22px;border-bottom:4px solid #151413}}
header img{{width:150px;display:block}}.tag{{display:inline-block;background:#151413;color:#fff;font:700 12px/1 "Noto Sans JP";padding:6px 9px;letter-spacing:.06em}}
h1{{font:900 clamp(26px,4.4vw,40px)/1.2 "Noto Sans JP";margin:10px 0 12px}}
.say{{background:#fff;border:2px solid #151413;padding:14px 18px;max-width:860px;position:relative;margin:0}}
.say::before{{content:"";position:absolute;left:-12px;bottom:22px;border:10px solid transparent;border-right-color:#151413;border-left:0}}
.brief{{display:grid;grid-template-columns:repeat(4,1fr);border-bottom:1px solid #151413}}.brief div{{padding:14px 16px 14px 0}}.brief b{{display:block;font:700 12px "Noto Sans JP";color:#77716A;letter-spacing:.08em}}
article{{display:grid;grid-template-columns:380px 1fr;gap:36px;padding:40px 0;border-bottom:1px solid #151413}}
.h{{display:flex;gap:14px;align-items:flex-end;margin-bottom:12px}}.h b{{font:900 72px/.8 Archivo;font-stretch:62%;color:#3F6E1E}}
h2{{font:900 22px/1.3 "Noto Sans JP";margin:0}}.tx>p{{margin:0 0 14px;font-size:14px}}
dl{{display:grid;grid-template-columns:56px 1fr;gap:6px 12px;margin:0 0 14px;font-size:14px;border-top:2px solid #151413;padding-top:12px}}dt{{font-weight:700;color:#3F6E1E}}dd{{margin:0}}
.u{{color:#6E695F}}.op{{display:block;text-align:center;background:#151413;color:#fff;text-decoration:none;font-weight:700;padding:14px}}.op:hover{{background:#3F6E1E}}
.im{{display:grid;grid-template-columns:1fr 170px;gap:16px;align-items:end}}
.pc,.sp{{display:block;border:2px solid #151413;overflow:hidden}}.pc img,.sp img{{width:100%;display:block}}.sp{{border-radius:18px}}
.notes{{padding:24px 0 60px;font-size:14px}}.notes h3{{font:900 16px "Noto Sans JP";margin:0 0 8px}}.notes ul{{margin:0;padding-left:1.2em}}
@media(max-width:960px){{article{{grid-template-columns:1fr}}header{{display:block}}header img{{width:84px;float:left;margin:0 14px 6px 0}}.say{{clear:both;margin-top:14px}}.say::before{{display:none}}.brief{{grid-template-columns:1fr 1fr}}.im{{grid-template-columns:1fr 110px}}}}
</style></head><body><div class="w">
<header><img src="mina.webp" alt="赤瀬ミナ"><div><span class="tag">デザインコンサル 赤瀬ミナ</span><h1>下部固定の再生バー 5案</h1>
<p class="say">章立て表示の本文を読みながら音を確かめられるよう、画面の下に貼り付く再生バーを5通り作りました。どれも本番と同じ章立て表示の上に重ねた実物です。本文を下まで送ってもバーは動かず、最後の段落も隠れません。違いはバーの見た目と載せる情報の量です。再生・シーク・前後の章・速度は実際に動くので、押して試してから番号を教えてください。</p></div></header>
<div class="brief"><div><b>対象</b>公開待ちコックピット（案9 校閲ゲラ型）の章立て表示</div><div><b>使う人</b>ユウキ1人</div><div><b>主な画面</b>PC。スマホ幅でも崩れない</div><div><b>本実装</b>番号が決まったら音羽レン</div></div>
<main>{cards}</main>
<div class="notes"><h3>5案に共通の決まりごと</h3><ul><li>本文の章見出し・時刻・段落を押すと、その位置から再生します（本番と同じ）。今の章は緑、今の段落は薄い黄色。</li><li>キー: <b>Space</b> 再生／停止、<b>←→</b> 15秒、<b>P</b> ポピ（仮）。</li><li>本文はダミーの1本で、音は鳴りません（時計だけ進みます）。ポピを足しても保存はされず、再読み込みで元に戻ります。</li></ul></div>
</div></body></html>''')
print('ok')
