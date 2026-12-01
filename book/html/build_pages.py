#!/usr/bin/env python3
"""產生 Calculus.html / ProbStat.html。

每個章節 = (id, 標題, tag, 內文樣板)
內文樣板裡用 {{code:N}} 插入由 gen_lib 產生的程式碼區塊，
用 {{vars:...}} 之類的佔位符在後續步驟填入。

執行：python3 build_pages.py
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from gen_lib import LEAN_DIR, collect_defined_names, render_block

CALC = os.path.join(LEAN_DIR, 'Calculus.lean')
PROB = os.path.join(LEAN_DIR, 'ProbStat.lean')


class Page:
    def __init__(self, lean_path, html_name, vars_name, title, sub):
        self.lean = lean_path
        self.html_name = html_name
        self.vars_name = vars_name
        self.title = title
        self.sub = sub
        self.defined = collect_defined_names(lean_path)
        self.blocks = []       # (key, html)
        self.vars = {}         # id -> dict

    def code(self, key, start, end, markers):
        html = render_block(self.lean, start, end, markers, self.defined)
        self.blocks.append((key, html))
        return '{{%s}}' % key

    def var(self, mid, n, r, t, b, u):
        self.vars[mid] = dict(n=n, r=r, t=t, b=b, u=u)
        return ''

    def render(self, body_html):
        for key, html in self.blocks:
            body_html = body_html.replace('{{%s}}' % key, html)
        # 產生 vars.js
        lines = ['/* ---------- 變數 metadata（%s）---------- */' % self.html_name,
                 'window.PAGE = {', '  vars: {']
        for mid, v in self.vars.items():
            lines.append('  %s: {n:%s, r:%s, t:%s, b:%s, u:%s},' % (
                json_str(mid), json_str(v['n']), json_str(v['r']), json_str(v['t']),
                json_str(v['b']), json_str(v['u'])))
        lines.append('  }')
        lines.append('};')
        open(os.path.join(HERE, self.vars_name), 'w', encoding='utf-8').write(
            '\n'.join(lines) + '\n')
        return body_html


def json_str(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'
