#!/usr/bin/env python3
"""bookkit — 電子書的共用組裝引擎。

每一本書（<code>html/&lt;book&gt;/</code>）只要提供：

* <code>config.py</code>：書名、章節表、片段表；
* <code>src/*.html</code>：各章的內容片段（純 HTML + <code>{{lean:key|標籤}}</code> 佔位）；

就能呼叫本模組產出 <code>index.html</code> 與各章 HTML。

設計要點：
  * Lean 程式碼由 leanhl.py 從原始碼**逐字**抽出（不可能與原檔不一致）；
  * 每個 Lean 片段預設**收合**在 <code>&lt;details&gt;</code> 裡，讀者點開才看見；
  * 樣式與互動來自上層的 <code>common.css</code> / <code>common.js</code>。
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))     # tools/
ROOT = os.path.dirname(HERE)                         # repo 根目錄
BOOKS = os.path.join(ROOT, 'html')                   # html/：各本書的所在目錄
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from leanhl import snippet, collect_defined_names, highlight, LEAN_DIR

# ------------------------------------------------------------------ 版面
HEAD = '''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<meta name="description" content="__DESC__">
<link rel="stylesheet" href="__CSS__">
<script src="__JS__" defer></script>
</head>
<body>

<header>
  <h1><a href="__HOME__" style="color:inherit;text-decoration:none">__BOOK__</a></h1>
  <span class="sub">__SUBTITLE__</span>
  <span class="spacer"></span>
  __NAVBUTTONS__
  <button class="btn" id="leanToggle">展開本章 Lean 程式碼</button>
  <button class="btn" id="themeBtn">切換深色</button>
</header>

<div class="layout">
<main id="main">
<div class="prose">

'''

FOOT = '''
</div>

<div class="chapnav">
__PREVNEXT__
</div>
</main>

<aside class="side">
  <h3>本章目錄</h3>
  <nav class="toc" id="toc"></nav>
  <hr>
  <h3>怎麼讀這一章</h3>
  <div class="box">
    <p style="margin:0 0 .4rem">正文是<strong>數學</strong>：定義、定理、證明的想法。</p>
    <p style="margin:0 0 .4rem">每個「▸ 對照 Lean 原始碼」是<strong>同一件事的機器檢查版本</strong>——
       點開才出現，可以完全跳過。</p>
    <p style="margin:0" class="empty">程式碼逐字取自 <code>Minilib</code>，
       與 <code>lean-minilib-1.165/Minilib/*.lean</code> 完全一致。</p>
  </div>
  <h3>全部章節</h3>
  <nav class="toc" id="chaplist">__CHAPLIST__</nav>
  __OTHERBOOKS__
</aside>
</div>

</body>
</html>
'''

OTHERBOX = '''<h3>其他書</h3>
  <nav class="toc" id="otherbooks">
%s
  </nav>'''


class Book:
    """一本電子書。

    參數
      key          書的代號（也用作目錄名，例如 <code>logic</code>）
      title        書名
      subtitle     副標
      chapters     [(章節 id, 章節標題, 一句話說明), ...]
      snippets     {key: (模組, 起點 regex, 終點 regex[, opts])}
      src_dir      內容片段目錄（相對於本檔案）
      out_dir      產出目錄（相對於本檔案）
      asset_prefix 上層資源的路徑前綴（例如 <code>../</code>）
    """

    def __init__(self, key, title, subtitle, chapters, snippets,
                 src_dir=None, out_dir=None, asset_prefix='../',
                 siblings=None, desc=''):
        self.key = key
        self.title = title
        self.subtitle = subtitle
        self.chapters = chapters
        self.snippets = snippets
        self.src_dir = src_dir or os.path.join(BOOKS, key, 'src')
        self.out_dir = out_dir or os.path.join(BOOKS, key)
        self.asset_prefix = asset_prefix
        self.siblings = siblings or []
        self.desc = desc

    # ------------------------------------------------------------ 片段
    def lean_block(self, key, label=None):
        spec = self.snippets[key]
        mod, start, end = spec[0], spec[1], spec[2]
        opts = spec[3] if len(spec) > 3 else {}
        raw = snippet(mod, start, end, 1, opts.get('trim', True), opts.get('start_occ'))
        defined = collect_defined_names(os.path.join(LEAN_DIR, mod + '.lean'))
        body = highlight(raw, defined)
        if label is None:
            label = opts.get('label', '對照 Lean 原始碼')
        return ('<details class="lean">\n'
                '<summary>%s<span class="src">Minilib/%s.lean</span></summary>\n'
                '<pre class="lean"><code>%s</code></pre>\n'
                '</details>' % (label, mod, body))

    def _expand(self, body):
        def repl(m):
            key, label = m.group(1), m.group(2)
            if key not in self.snippets:
                raise SystemExit('未定義的 Lean 片段：%s' % key)
            return self.lean_block(key, label)

        body = re.sub(r'\{\{lean:([A-Za-z0-9_]+)(?:\|(.*?))?\}\}', repl, body)
        if '{{lean:' in body:
            raise SystemExit('%s 仍有未取代的 {{lean:...}} 佔位符' % self.key)
        return body

    # ------------------------------------------------------------ 導覽
    def chapter_label(self, idx):
        """章節標號：正文章用「第 N 章」，附錄用「附錄 A」。"""
        cid = self.chapters[idx][0]
        if cid.startswith('app'):
            return '附錄 ' + cid[3].upper()
        return '第 %d 章' % (idx + 1)

    def chaplist(self, current=None):
        out = []
        for i, (cid, ctitle, _) in enumerate(self.chapters):
            cls = ' class="active"' if cid == current else ''
            num = cid[3].upper() if cid.startswith('app') else '%02d' % (i + 1)
            out.append('<a href="%s.html"%s><span class="n">%s</span>%s</a>'
                       % (cid, cls, num, ctitle))
        return '\n'.join(out)

    def otherbooks(self, current):
        if not self.siblings:
            return ''
        items = []
        for k, t, href in self.siblings:
            if k == current:
                continue
            items.append('<a href="%s"><span class="n">▤</span>%s</a>' % (href, t))
        if not items:
            return ''
        return OTHERBOX % '\n'.join(items)

    def header_buttons(self, current):
        out = ['<a class="btn" href="%sindex.html">全部書籍</a>' % self.asset_prefix,
               '<a class="btn" href="index.html">目錄</a>']
        for i, (cid, ctitle, _) in enumerate(self.chapters):
            if cid == current:
                label = self.chapter_label(i)
                out.append('<a class="btn current" href="%s.html">%s</a>' % (cid, label))
                if i > 0:
                    out.append('<a class="btn" href="%s.html">← 上章</a>' % self.chapters[i - 1][0])
                if i < len(self.chapters) - 1:
                    out.append('<a class="btn" href="%s.html">下章 →</a>' % self.chapters[i + 1][0])
                break
        return '\n  '.join(out)

    def chapnav(self, current):
        idx = next((i for i, c in enumerate(self.chapters) if c[0] == current), 0)
        out = []
        if idx == 0:
            out.append('<a href="index.html"><span class="lbl">← 回到</span>本書目錄</a>')
        else:
            p = self.chapters[idx - 1]
            out.append('<a href="%s.html"><span class="lbl">← %s</span>%s</a>'
                       % (p[0], self.chapter_label(idx - 1), p[1]))
        if idx < len(self.chapters) - 1:
            n = self.chapters[idx + 1]
            out.append('<a class="next" href="%s.html"><span class="lbl">%s →</span>%s</a>'
                       % (n[0], self.chapter_label(idx + 1), n[1]))
        else:
            out.append('<a class="next" href="index.html">'
                       '<span class="lbl">讀完了 →</span>回到本書目錄</a>')
        return '\n'.join(out)

    # ------------------------------------------------------------ 產出
    def build_chapter(self, idx):
        cid, ctitle, cdesc = self.chapters[idx]
        src = os.path.join(self.src_dir, cid + '.html')
        body = self._expand(open(src, encoding='utf-8').read())
        label = self.chapter_label(idx)
        page = (HEAD
                .replace('__TITLE__', '%s　%s — %s' % (label, ctitle, self.title))
                .replace('__DESC__', cdesc)
                .replace('__BOOK__', self.title)
                .replace('__SUBTITLE__', '%s　%s' % (label, ctitle))
                .replace('__HOME__', 'index.html')
                .replace('__CSS__', self.asset_prefix + 'common.css')
                .replace('__JS__', self.asset_prefix + 'common.js')
                .replace('__NAVBUTTONS__', self.header_buttons(cid))
                + body
                + FOOT.replace('__PREVNEXT__', self.chapnav(cid))
                       .replace('__CHAPLIST__', self.chaplist(cid))
                       .replace('__OTHERBOOKS__', self.otherbooks(self.key)))
        out = os.path.join(self.out_dir, cid + '.html')
        open(out, 'w', encoding='utf-8').write(page)
        print('wrote', out, len(page), 'bytes')

    def build_index(self, index_src=None):
        src = index_src or os.path.join(self.src_dir, 'index.html')
        cards = []
        for i, (cid, ctitle, cdesc) in enumerate(self.chapters):
            body = open(os.path.join(self.src_dir, cid + '.html'), encoding='utf-8').read()
            first = ''
            m = re.search(r'<p class="lead">(.*?)</p>', body, re.S)
            if m:
                first = re.sub(r'<[^>]+>', '', m.group(1)).strip()
            num = cid[3].upper() if cid.startswith('app') else '%02d' % (i + 1)
            cards.append('''  <a class="card" href="%s.html">
    <div class="card-head"><span class="n">%s</span><span class="t">%s</span></div>
    <p>%s</p>
    <div class="card-foot"><span class="d">%s</span><span class="go">開始閱讀 →</span></div>
  </a>''' % (cid, num, ctitle, first, cdesc))
        page = open(src, encoding='utf-8').read()
        page = page.replace('__CARDS__', '\n'.join(cards))
        page = page.replace('__TITLE__', self.title)
        page = page.replace('__SUBTITLE__', self.subtitle)
        page = page.replace('__BOOK__', self.title)
        page = page.replace('__CSS__', self.asset_prefix + 'common.css')
        page = page.replace('__JS__', self.asset_prefix + 'common.js')
        page = page.replace('__HOME__', 'index.html')
        page = page.replace('__NAVBUTTONS__',
                             '<a class="btn" href="%sindex.html">全部書籍</a>\n'
                             '  <a class="btn current" href="index.html">目錄</a>'
                             % self.asset_prefix)
        page = page.replace('__CHAPLIST__', self.chaplist())
        page = page.replace('__OTHERBOOKS__', self.otherbooks(self.key))
        out = os.path.join(self.out_dir, 'index.html')
        open(out, 'w', encoding='utf-8').write(page)
        print('wrote', out, len(page), 'bytes')

    def build(self, only=None):
        if only:
            for i, c in enumerate(self.chapters):
                if c[0] == only:
                    self.build_chapter(i)
                    return
            raise SystemExit('未知章節：%s' % only)
        for i in range(len(self.chapters)):
            self.build_chapter(i)
        self.build_index()


def run(book, argv=None):
    """命令列介面：<code>python3 build.py [章節 id]</code>。"""
    argv = argv if argv is not None else sys.argv[1:]
    if argv and argv[0] not in ('all',):
        book.build(only=argv[0])
    else:
        book.build()
