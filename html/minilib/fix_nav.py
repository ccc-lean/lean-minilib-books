#!/usr/bin/env python3
"""把所有 .html 的頁首導覽列統一成「連到所有頁面」。

用法：python3 fix_nav.py
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

PAGES = ['Logic', 'Algebra', 'Set', 'Geometry', 'Calculus', 'ProbStat']


def nav_html(current):
    out = ['  <a class="btn" href="index.html">首頁</a>']
    for p in PAGES:
        cls = 'btn current' if p == current else 'btn'
        out.append('  <a class="%s" href="%s.html">%s.lean</a>' % (cls, p, p))
    return '\n'.join(out)


def main():
    for p in PAGES:
        path = os.path.join(HERE, p + '.html')
        if not os.path.exists(path):
            continue
        s = open(path, encoding='utf-8').read()
        m = re.search(r'( *<span class="spacer"></span>\n)(.*?)(\n *<button class="btn" id="themeBtn">)', s, re.S)
        if not m:
            print('SKIP (no nav):', p)
            continue
        new = m.group(1) + nav_html(p) + m.group(3)
        s = s[:m.start()] + new + s[m.end():]
        open(path, 'w', encoding='utf-8').write(s)
        print('nav updated:', p)


if __name__ == '__main__':
    main()
