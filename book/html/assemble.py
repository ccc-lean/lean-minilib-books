#!/usr/bin/env python3
"""組裝 Calculus.html / ProbStat.html。

用法：python3 assemble.py calculus
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

HEAD = '''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Minilib / __PAGE__.lean — 互動式逐行註解</title>
<link rel="stylesheet" href="common.css">
<script src="__VARS__.js"></script><script src="common.js" defer></script>
</head>
<body>

<header>
  <h1>Minilib / __PAGE__.lean</h1>
  <span class="sub">__SUB__</span>
  <span class="spacer"></span>
  <a class="btn" href="Logic.html">Logic.lean</a>
  <a class="btn" href="Algebra.html">Algebra.lean</a>
  <a class="btn" href="Set.html">Set.lean</a>
  <a class="btn" href="Geometry.html">Geometry.lean</a>
  <a class="btn" href="Calculus.html">Calculus.lean</a>
  <a class="btn" href="ProbStat.html">ProbStat.lean</a>
  <button class="btn" id="themeBtn">切換深色</button>
  <button class="btn" id="clearBtn">清除選取 (Esc)</button>
</header>

<div class="layout">
<main id="main">

<div class="quote">
  <p style="margin:0"><strong>怎麼用這份文件</strong></p>
  <ul class="tight" style="margin-bottom:0">
    <li>在程式碼中<strong>點擊任何彩色變數</strong>：右側面板顯示它的型別、誰綁定它、它流向哪裡，並且全頁同名的出現位置一起高亮。</li>
    <li><strong>滑過（hover）</strong>變數會浮現小卡片；點空白處或按 <code>Esc</code> 取消選取。</li>
    <li>顏色代表「綁定的來源」：<span class="mono" style="color:var(--r-pi)">紫</span> 隱式參數 <span class="mono">{...}</span>、
      <span class="mono" style="color:var(--r-pe)">藍</span> 顯式參數 <span class="mono">(...)</span>、
      <span class="mono" style="color:var(--r-lambda)">綠</span> <span class="mono">fun</span> 綁定、
      <span class="mono" style="color:var(--r-case)">黃</span> 分支綁定 <span class="mono">inl/inr</span>、
      <span class="mono" style="color:var(--r-local)">紅</span> 局部 <span class="mono">have</span>、
      <span class="mono" style="color:var(--r-hole)">灰</span> 洞 <span class="mono">?_</span>、
      <span class="mono" style="color:var(--r-builtin)">橘</span> 內建／本層定理。</li>
  </ul>
</div>

'''

FOOT = '''
</main>

<aside class="side">
  <h3>目錄</h3>
  <nav class="toc" id="toc"></nav>
  <hr>
  <h3>綁定圖例</h3>
  <div class="legend">
    <div><span class="dot" style="background:var(--r-pi)"></span>隱式參數 <span class="mono">{x : T}</span></div>
    <div><span class="dot" style="background:var(--r-pe)"></span>顯式參數 <span class="mono">(x : T)</span></div>
    <div><span class="dot" style="background:var(--r-lambda)"></span><span class="mono">fun</span> 綁定的參數</div>
    <div><span class="dot" style="background:var(--r-case)"></span>分支綁定 <span class="mono">inl/inr</span></div>
    <div><span class="dot" style="background:var(--r-local)"></span>局部 <span class="mono">have</span> / 模式匹配</div>
    <div><span class="dot" style="background:var(--r-hole)"></span>洞 <span class="mono">?_</span></div>
    <div><span class="dot" style="background:var(--r-builtin)"></span>內建 / 本層定理</div>
  </div>
  <h3>檢視器</h3>
  <div class="box" id="inspector">
    <div class="empty">點擊程式碼中的彩色變數，這裡會顯示它的型別與資料流。</div>
  </div>
</aside>
</div>

<div id="tip"></div>

</body>
</html>
'''


def load_blocks(path):
    """讀取 build_*.py 產生的 code block 對照表。"""
    blocks = {}
    if not os.path.exists(path):
        return blocks
    cur = None
    buf = []
    for line in open(path, encoding='utf-8').read().split('\n'):
        if line.startswith('@@@'):
            if cur is not None:
                blocks[cur] = '\n'.join(buf).rstrip('\n')
            cur = line[3:]
            buf = []
        elif cur is not None:
            buf.append(line)
    if cur is not None:
        blocks[cur] = '\n'.join(buf).rstrip('\n')
    return blocks


def build(page, sub, parts, blockfile):
    body = ''
    for p in parts:
        body += open(os.path.join(HERE, 'parts', p), encoding='utf-8').read()
    blocks = load_blocks(os.path.join(HERE, 'parts', blockfile))
    for key, html in blocks.items():
        body = body.replace('{{%s}}' % key, html)
    head = (HEAD.replace('__PAGE__', page).replace('__SUB__', sub)
                .replace('__VARS__', page.lower() + '-vars'))
    out = head + body + FOOT
    out = out.replace('<a class="btn" href="%s.html">' % page,
                      '<a class="btn current" href="%s.html">' % page)
    path = os.path.join(HERE, page + '.html')
    open(path, 'w', encoding='utf-8').write(out)
    print('wrote', path, len(out), 'bytes,', len(blocks), 'code blocks')


if __name__ == '__main__':
    which = sys.argv[1]
    if which == 'calculus':
        build('Calculus', '互動式逐行註解：實數的公理化',
              ['calc_p1.html', 'calc_p2.html', 'calc_p3.html',
               'calc_p4.html', 'calc_p5.html'], 'calc_blocks.txt')
    elif which == 'probstat':
        build('ProbStat', '互動式逐行註解：機率空間與有限統計',
              ['prob_p1.html', 'prob_p2.html', 'prob_p3.html',
               'prob_p4.html', 'prob_p5.html'], 'prob_blocks.txt')
