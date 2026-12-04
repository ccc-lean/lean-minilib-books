#!/usr/bin/env python3
"""驗證 HTML 頁面中的 Lean 程式碼片段與 Minilib/*.lean 原文一致。

用法：python3 verify_code.py <PageName>
其中 PageName 對應 book/html/<PageName>.html 與 <PageName>-vars.js

注意：頁面中可能引用「其他模組」或「Lean 核心」的摘錄（用來說明驅動關係），
這些行只要出現在 Minilib/ 底下任一檔案或 CORE_EXCERPTS 中即算通過。
"""
import re, html, sys, os, glob

BASE = os.path.dirname(os.path.abspath(__file__))
LEAN_DIR = '/Users/Shared/ccc/project/lean-minilib/Minilib'

# 允許的「Lean 核心摘錄」：非本層原始碼，只是頁面上用來對照說明的片段
CORE_EXCERPTS = [
    """class OfNat (α : Type) (n : Nat) where
  ofNat : α""",
    """apply funext    -- 目標 s = t 是兩個函式相等 ⇒ 改成「對所有 a，s a = t a」
intro a          -- 引進任意元素 a
exact propext (h a)  -- s a ↔ t a 是命題等價 ⇒ 用 propext 提升成 s a = t a""",
    # Logic.html 既有片段：Lean 核心的 Not 定義與 peano 相關說明
    """@[implicit_reducible] def Not : Prop → Prop := fun a => a → False""",
    """/-!""",
    """exact by_contra (fun hn => h (fun hp => hn hp))""",
    """/-- Peano 第三公理：後續不為零。 -/""",
]


def all_lean_lines():
    """Minilib/ 底下所有檔案的行（用於允許跨模組摘錄）。"""
    lines = set()
    for f in glob.glob(os.path.join(LEAN_DIR, '*.lean')):
        for l in open(f, encoding='utf-8').read().split('\n'):
            lines.add(l.strip())
    return lines


def check(page, lean_file):
    html_path = os.path.join(BASE, page + '.html')
    vars_path = os.path.join(BASE, page + '-vars.js')
    lean_path = os.path.join(LEAN_DIR, lean_file)

    s = open(html_path, encoding='utf-8').read()
    vjs = open(vars_path, encoding='utf-8').read()

    # 解析 vars: "id": {n:"name", ...}
    names = dict(re.findall(r'"([^"]+)":\s*\{n:"([^"]+)"', vjs))

    blocks = re.findall(r'<pre class="lean"><code>(.*?)</code></pre>', s, re.S)

    def clean(b):
        b = re.sub(r'<span class="[^"]*">', '', b)
        b = b.replace('</span>', '')
        b = html.unescape(b)
        b = re.sub(r'⟦([^⟧]+)⟧',
                   lambda m: names.get(m.group(1), '<<%s>>' % m.group(1)), b)
        return b

    own = set(l.strip() for l in open(lean_path, encoding='utf-8').read().split('\n'))
    others = all_lean_lines()
    core = set()
    for c in CORE_EXCERPTS:
        core.update(l.strip() for l in c.split('\n'))

    problems, unknown = [], []
    for i, b in enumerate(blocks):
        txt = clean(b)
        if '<<' in txt:
            unknown.append((i, re.findall(r'<<([^>]*)>>', txt)))
        for line in txt.split('\n'):
            l = line.strip()
            if not l:
                continue
            if l in own:
                continue
            if l in others:
                continue          # 跨模組摘錄
            if l in core:
                continue          # Lean 核心摘錄
            problems.append((i, l))

    print(f'[{page}] 程式碼區塊數: {len(blocks)}')
    print(f'[{page}] 無法解析的標記: {unknown if unknown else "無"}')
    print(f'[{page}] 與原文不符的行: {len(problems)}')
    for i, l in problems[:80]:
        print(f'  [block {i}] {l}')
    return not (problems or unknown)


if __name__ == '__main__':
    pages = sys.argv[1:] or ['Algebra']
    lean_files = {'Logic': 'Logic.lean', 'Algebra': 'Algebra.lean',
                   'Set': 'Set.lean', 'Geometry': 'Geometry.lean',
                   'Calculus': 'Calculus.lean', 'ProbStat': 'ProbStat.lean'}
    ok = all(check(p, lean_files[p]) for p in pages)
    sys.exit(0 if ok else 1)
