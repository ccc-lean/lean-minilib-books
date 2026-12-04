#!/usr/bin/env python3
"""build_all —— 產生 html/index.html（所有書籍的總目錄）。

用法：
    python3 tools/build_all.py            # 只產生總目錄
    python3 tools/build_all.py --all      # 順便重建所有書

總目錄會自動讀取每一本書的 config（章節表、標題、說明），
所以新增一本書只要在 html/<book>/build.py 裡定義 BOOK，
再把書名加到 BOOKS 清單即可。
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
HTML = os.path.join(ROOT, 'html')
if HERE not in sys.path:
    sys.path.insert(0, HERE)

# 全部書籍（順序即總目錄的排列順序）
BOOKS = [
    ('calculus', '微積分：從直覺到形式化', '從導數到黎曼積分，順帶把極限與完备性講清楚。',
     '12 章', '數學 · 微積分'),
    ('logic', '邏輯：從命題到形式化', '整個數學只需要一條公理：排中律。',
     '8 章', '數學 · 邏輯'),
    ('algebra', '代數學：從運算律到群論', '把「怎麼算」換成「遵守什麼律」。',
     '11 章', '數學 · 代數'),
    ('geometry', '幾何學：從座標到定理', '把點變成數之後，畢氏定理只是一行代數。',
     '11 章', '數學 · 幾何'),
    ('probstat', '機率統計：從公理到中央極限定理', '整個機率論只有五條公理，其餘全是推論。',
     '13 章', '數學 · 機率統計'),
    ('linalg', '線性代數：從矩陣到特徵值', '唯一性定理是樞紐：行列式由兩條性質唯一決定。',
     '14 章', '數學 · 線性代數'),
    ('measure', '測度論：從外測度到 Lebesgue 測度', '先給上界，再問哪些集合的切分是精確的。',
     '12 章', '數學 · 測度論'),
    ('sets', '集合論：從集合代數到 Cantor 定理', '所有數學的共同語言：外延性、單射、對角線法。',
     '11 章', '數學 · 集合論'),
    ('analysis', '分析學：從極限到逼近定理', '把「趨近」變成可以計算的東西；只有一層需要完備性。',
     '12 章', '數學 · 分析'),
    ('funcana', '從測度到頻譜：泛函分析、希爾伯特空間與傅立葉理論導論',
     '從 σ-代數與測度出發，經 Banach 空間與 Hilbert 空間，收束在傅立葉分析。',
     '12 章 + 3 附錄', '數學 · 泛函分析'),
]

# 舊版書籍（自帶資源，不透過 bookkit 產生）
LEGACY = [
    ('minilib', 'Minilib 互動式逐行註解數學書',
     '整個 Minilib 函式庫的互動式註解版：點擊變數可看型別與資料流。',
     '6 章', '互動式 · 逐行註解'),
]

TEMPLATE = '''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<meta name="description" content="__DESC__">
<link rel="stylesheet" href="common.css">
<style>
.hero{text-align:center;padding:2.8rem 1.2rem 2rem;border:1px solid var(--line);
  border-radius:14px;background:var(--panel);margin-bottom:1.8rem}
.hero h2{margin:0 0 .45rem;font-size:2rem;letter-spacing:.01em}
.hero .tagline{color:var(--muted);font-size:1.05rem;margin:0 0 1.2rem}
.hero .row{display:flex;gap:.6rem;justify-content:center;flex-wrap:wrap;margin-top:.4rem}

.lead-in{max-width:46em;margin:0 auto 1.8rem;font-size:1.04rem;text-align:center}

.books{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:1.1rem;
  max-width:1180px;margin:0 auto}
a.book{display:flex;flex-direction:column;border:1px solid var(--line);border-radius:14px;
  background:var(--bg);overflow:hidden;transition:border-color .15s,box-shadow .15s;
  text-decoration:none;color:inherit}
a.book:hover{border-color:var(--accent);box-shadow:var(--shadow)}
.book-head{display:flex;align-items:baseline;gap:.55rem;padding:.7rem .95rem;
  background:var(--panel);border-bottom:1px solid var(--line)}
.book-head .n{font-family:"JetBrains Mono",Menlo,monospace;font-size:.72rem;color:var(--muted)}
.book-head .t{font-weight:700;font-size:1rem;font-family:"Noto Sans TC","PingFang TC",sans-serif}
.book-body{padding:.8rem .95rem;flex:1;font-size:.89rem;
  font-family:"Noto Sans TC","PingFang TC",sans-serif;line-height:1.75;color:var(--fg)}
.book-foot{display:flex;align-items:center;gap:.5rem;flex-wrap:wrap;
  padding:.55rem .95rem;border-top:1px solid var(--line);background:var(--panel);
  font-family:"Noto Sans TC","PingFang TC",sans-serif;font-size:.76rem;color:var(--muted)}
.book-foot .tag{border:1px solid var(--line);border-radius:99px;padding:.05rem .5rem}
.book-foot .go{margin-left:auto;color:var(--accent);font-weight:600}
a.book:hover .book-foot .go{text-decoration:underline}

.legacy{margin-top:1.2rem;border-top:1px dashed var(--line);padding-top:1rem}
.legacy h3{font-size:.86rem;color:var(--muted);letter-spacing:.04em;margin:0 0 .7rem;
  font-family:"Noto Sans TC","PingFang TC",sans-serif;text-transform:uppercase}
.howto{max-width:54em;margin:2rem auto 0;border:1px solid var(--line);border-radius:12px;
  background:var(--panel);padding:1.1rem 1.3rem}
.howto h3{margin:.1rem 0 .6rem;font-size:1rem;font-family:"Noto Sans TC","PingFang TC",sans-serif}
.howto ul{margin:.3rem 0;padding-left:1.3rem}
.howto li{margin:.3rem 0;font-size:.93rem}
@media(max-width:640px){.hero h2{font-size:1.4rem}}
</style>
<script src="common.js" defer></script>
</head>
<body>

<header>
  <h1>Minilib 電子書</h1>
  <span class="sub">以數學為主體、Lean 形式化為參照</span>
  <span class="spacer"></span>
  <button class="btn" id="themeBtn">切換深色</button>
</header>

<div class="layout">
<main id="main">
<div class="prose">

<section class="sec" id="intro">
  <div class="hero">
    <h2>Minilib 電子書</h2>
    <p class="tagline">同一批定理，兩個版本：給人讀的，和給機器檢查的。</p>
    <div class="row">
      <a class="btn current" href="#books">看全部書籍</a>
    </div>
  </div>

  <p class="lead-in">每一本書的正文都是<strong>純數學</strong>：定義、定理、證明的想法。
  旁邊附上的 Lean 版本<strong>預設收合</strong>——想確認「這話到底對不對」時才打開。
  程式碼逐字取自 <code>Minilib</code> 函式庫，與原始碼完全一致。</p>
</section>

<section class="sec" id="books">
  <h2>書籍 <span class="tag">__COUNT__ 本</span></h2>
  <div class="body">
    <div class="books">
__CARDS__
    </div>
    <div class="legacy">
      <h3>其他</h3>
      <div class="books">
__LEGACY__
      </div>
    </div>
  </div>
</section>

<section class="sec" id="howto">
  <h2>怎麼用 <span class="tag">說明</span></h2>
  <div class="body">
    <div class="howto" style="margin:0">
      <h3>每一本書都一樣的規則</h3>
      <ul>
        <li><strong>數學優先</strong>：正文只有數學，沒有 Lean 語法教學。</li>
        <li><strong>點選才對照</strong>：每個「▸ 對照：…」區塊預設收合；
        右上角有「展開／收合本章 Lean 程式碼」的一鍵切換。</li>
        <li><strong>由淺入深</strong>：每章都有「本章要點」複習。</li>
        <li><strong>可驗證</strong>：程式碼逐字取自
        <code>lean-minilib-1.165/Minilib/*.lean</code>，不可能與原檔不一致。</li>
      </ul>
    </div>
  </div>
</section>

</div>
</main>

<aside class="side">
  <h3>本書目錄</h3>
  <nav class="toc" id="toc"></nav>
  <hr>
  <h3>全部書籍</h3>
  <nav class="toc" id="chaplist">__BOOKLIST__</nav>
</aside>
</div>

</body>
</html>
'''


def load_book(key):
    """讀取 html/<key>/build.py 裡定義的 BOOK 物件。"""
    path = os.path.join(HTML, key, 'build.py')
    if not os.path.exists(path):
        return None
    spec = importlib.util.spec_from_file_location('book_%s' % key, path)
    mod = importlib.util.module_from_spec(spec)
    bookdir = os.path.dirname(path)
    if bookdir not in sys.path:
        sys.path.insert(0, bookdir)
    # build.py 裡是 `from snippets import S`；先把該書的 snippets 以獨立名字載入，
    # 再註冊成 'snippets'，避免多本書互相污染快取。
    spath = os.path.join(bookdir, 'snippets.py')
    if os.path.exists(spath):
        sspec = importlib.util.spec_from_file_location('snippets_%s' % key, spath)
        smod = importlib.util.module_from_spec(sspec)
        sspec.loader.exec_module(smod)
        sys.modules['snippets'] = smod
    spec.loader.exec_module(mod)
    return getattr(mod, 'BOOK', None)


def card(key, title, desc, nch, tag, idx):
    return '''  <a class="book" href="%s/index.html">
    <div class="book-head"><span class="n">%02d</span><span class="t">%s</span></div>
    <div class="book-body">%s</div>
    <div class="book-foot"><span class="tag">%s</span><span class="tag">%s</span>
      <span class="go">開始閱讀 →</span></div>
  </a>''' % (key, idx, title, desc, tag, nch)


def build():
    cards = []
    booklist = []
    for i, (key, title, desc, nch, tag) in enumerate(BOOKS):
        b = load_book(key)
        if b is not None:
            title = b.title
            desc = b.desc or desc
            nch = getattr(b, 'nch_label', None) or ('%d 章' % len(b.chapters))
        cards.append(card(key, title, desc, nch, tag, i + 1))
        booklist.append('<a href="%s/index.html"><span class="n">▤</span>%s</a>' % (key, title))

    legacy = []
    for i, (key, title, desc, nch, tag) in enumerate(LEGACY):
        legacy.append(card(key, title, desc, nch, tag, len(BOOKS) + i + 1))
        booklist.append('<a href="%s/index.html"><span class="n">▤</span>%s</a>' % (key, title))

    page = (TEMPLATE
            .replace('__TITLE__', 'Minilib 電子書')
            .replace('__DESC__', '以數學為主體、Lean 形式化為參照的教科書系列')
            .replace('__COUNT__', str(len(BOOKS)))
            .replace('__CARDS__', '\n'.join(cards))
            .replace('__LEGACY__', '\n'.join(legacy))
            .replace('__BOOKLIST__', '\n'.join(booklist)))
    out = os.path.join(HTML, 'index.html')
    open(out, 'w', encoding='utf-8').write(page)
    print('wrote', out, len(page), 'bytes')


if __name__ == '__main__':
    if '--all' in sys.argv:
        for key, _, _, _, _ in BOOKS:
            path = os.path.join(HTML, key, 'build.py')
            if os.path.exists(path):
                os.system('%s %s' % (sys.executable, path))
    build()
