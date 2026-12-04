#!/usr/bin/env python3
"""產生 Calculus.html 的程式碼區塊與變數 metadata（配合 assemble.py）。

v0.26 起微積分層已拆成 Order／Real／Limits／RealAnalysis 四個模組；
`Minilib.Calculus` 僅為匯入彙總檔。

**區塊以「行錨點」定位，而非硬編碼行號**：
錨點為 (定位 regex, 目標 regex, 方向, 第幾個相符)——定位 regex 在模組中必須唯一，
目標 regex 則從定位行往指定方向找到的第 n 個相符行。
如此一來原始碼插入或刪除行時不必重算行號，只要錨點文字沒被改掉即可。
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from build_pages import (Page, CALC, ORDER, REAL, LIMITS, REALANALYSIS,
                         CALC_MODULES)
from gen_lib import render_block, collect_defined_names

P = Page(CALC, 'Calculus.html', 'calculus-vars.js', '', '')
D = set()
for _m in CALC_MODULES:
    D |= collect_defined_names(_m)

_SRC = {}


def _lines(mod):
    if mod not in _SRC:
        _SRC[mod] = open(mod, encoding='utf-8').read().split('\n')
    return _SRC[mod]


def _find(mod, locator, target, direction=1, nth=1):
    """定位行（locator 必須唯一）之後，往 direction 方向找第 nth 個 target。"""
    ls = _lines(mod)
    hits = [i for i, l in enumerate(ls, 1) if re.search(locator, l)]
    if len(hits) != 1:
        raise SystemExit('定位錨點不唯一：%s / %r -> %s' % (mod, locator, hits))
    i = hits[0]
    rng = range(i, len(ls) + 1) if direction > 0 else range(i, 0, -1)
    c = 0
    for j in rng:
        if re.search(target, ls[j - 1]):
            c += 1
            if c == nth:
                return j
    raise SystemExit('目標錨點找不到：%s / %r' % (mod, target))


def mblk(key, segments, markers):
    """跨模組的區塊：segments = [(mod, 起錨點, 止錨點), ...]
    markers = [(mod, 定位錨點, 目標錨點, 方向, 第幾個, 識別字, 出現次數, id), ...]"""
    segs = []
    for mod, sp, ep in segments:
        segs.append((mod, _find(mod, *sp), _find(mod, *ep)))
    marks = []
    for mod, loc, tgt, direction, nth, ident, occ, mid in markers:
        marks.append((_find(mod, loc, tgt, direction, nth), ident, occ, mid))
    return P.code_multi(key, segs, marks)


# --------------------------------------------------------------- 程式碼區塊
mblk('c_skel', [
    (ORDER, ('/\\-\\-\\ 線性有序域：域加上線性序與兩條相容性公理。\\ \\-/', '/\\-\\-\\ 線性有序域：域加上線性序與兩條相容性公理。\\ \\-/', 1, 1), ('\\ \\ zero_le_one\\ :\\ \\(0\\ :\\ F\\)\\ ≤\\ 1', '\\ \\ zero_le_one\\ :\\ \\(0\\ :\\ F\\)\\ ≤\\ 1', 1, 1)),
    (REAL, ('/\\-\\-\\ 實數型別（公理化）。\\ \\-/', '/\\-\\-\\ 實數型別（公理化）。\\ \\-/', 1, 1), ('attribute\\ \\[instance\\]\\ instLinearOrderedFieldReal', 'attribute\\ \\[instance\\]\\ instLinearOrderedFieldReal', 1, 1)),
], [
    (REAL, 'axiom\\ Real\\ :\\ Type', 'axiom\\ Real\\ :\\ Type', 1, 1, 'Real', 1, 'c0-Real'),
    (ORDER, 'class\\ LinearOrderedField\\ \\(F\\ :\\ Type\\)\\ extends\\ Field\\ F,\\ LE\\ F\\ where', 'class\\ LinearOrderedField\\ \\(F\\ :\\ Type\\)\\ extends\\ Field\\ F,\\ LE\\ F\\ where', 1, 1, 'LinearOrderedField', 1, 'c0-LOF'),
    (ORDER, 'class\\ LinearOrderedField\\ \\(F\\ :\\ Type\\)\\ extends\\ Field\\ F,\\ LE\\ F\\ where', 'class\\ LinearOrderedField\\ \\(F\\ :\\ Type\\)\\ extends\\ Field\\ F,\\ LE\\ F\\ where', 1, 1, 'F', 1, 'c0-F'),
    (REAL, 'axiom\\ instLinearOrderedFieldReal\\ :\\ LinearOrderedField\\ Real', 'axiom\\ instLinearOrderedFieldReal\\ :\\ LinearOrderedField\\ Real', 1, 1, 'instLinearOrderedFieldReal', 1, 'c0-inst'),
])

mblk('c_natcast', [
    (REAL, ('/\\-\\-\\ 自然數嵌入實數（遞迴定義，零新公理）。\\ \\-/', '/\\-\\-\\ 自然數嵌入實數（遞迴定義，零新公理）。\\ \\-/', 1, 1), ('/\\-\\-\\ 嵌入非負。\\ \\-/', 'open\\ LinearOrderedField\\ Ring', -1, 1)),
], [
    (REAL, 'noncomputable\\ def\\ natCast\\ :\\ Nat\\ →\\ Real', 'noncomputable\\ def\\ natCast\\ :\\ Nat\\ →\\ Real', 1, 1, 'natCast', 1, 'c1-natCast'),
    (REAL, 'noncomputable\\ def\\ natCast\\ :\\ Nat\\ →\\ Real', 'noncomputable\\ def\\ natCast\\ :\\ Nat\\ →\\ Real', 1, 1, 'Nat', 1, 'c1-Nat'),
    (REAL, 'noncomputable\\ instance\\ \\(n\\ :\\ Nat\\)\\ :\\ OfNat\\ Real\\ \\(n\\ \\+\\ 2\\)\\ :=\\ ⟨natCast\\ \\(n\\ \\+\\ 2\\)⟩', 'noncomputable\\ instance\\ \\(n\\ :\\ Nat\\)\\ :\\ OfNat\\ Real\\ \\(n\\ \\+\\ 2\\)\\ :=\\ ⟨natCast\\ \\(n\\ \\+\\ 2\\)⟩', 1, 1, 'OfNat', 1, 'c1-OfNat'),
    (REAL, 'noncomputable\\ instance\\ \\(n\\ :\\ Nat\\)\\ :\\ OfNat\\ Real\\ \\(n\\ \\+\\ 2\\)\\ :=\\ ⟨natCast\\ \\(n\\ \\+\\ 2\\)⟩', 'noncomputable\\ instance\\ \\(n\\ :\\ Nat\\)\\ :\\ OfNat\\ Real\\ \\(n\\ \\+\\ 2\\)\\ :=\\ ⟨natCast\\ \\(n\\ \\+\\ 2\\)⟩', 1, 1, 'Real', 1, 'c1-Real'),
    (REAL, 'noncomputable\\ instance\\ \\(n\\ :\\ Nat\\)\\ :\\ OfNat\\ Real\\ \\(n\\ \\+\\ 2\\)\\ :=\\ ⟨natCast\\ \\(n\\ \\+\\ 2\\)⟩', 'noncomputable\\ instance\\ \\(n\\ :\\ Nat\\)\\ :\\ OfNat\\ Real\\ \\(n\\ \\+\\ 2\\)\\ :=\\ ⟨natCast\\ \\(n\\ \\+\\ 2\\)⟩', 1, 1, '2', 1, 'c1-two'),
    (REAL, 'axiom\\ completeness\\ \\(s\\ :\\ Set\\ Real\\)\\ :', 'axiom\\ completeness\\ \\(s\\ :\\ Set\\ Real\\)\\ :', 1, 1, 'completeness', 1, 'c1-completeness'),
    (REAL, 'axiom\\ completeness\\ \\(s\\ :\\ Set\\ Real\\)\\ :', 'axiom\\ completeness\\ \\(s\\ :\\ Set\\ Real\\)\\ :', 1, 1, 's', 1, 'c1-s'),
])

mblk('c_ord', [
    (ORDER, ('/\\-\\-\\ 嚴格序。\\ \\-/', 'variable\\ \\{F\\ :\\ Type\\}\\ \\[LinearOrderedField\\ F\\]', -1, 1), ('/\\-\\-\\ 兩倍為零則為零（有序域版）。\\ \\-/', '\\ \\ exact\\ h2', -1, 1)),
], [
    (ORDER, 'instance\\ :\\ LT\\ F\\ :=\\ ⟨fun\\ a\\ b\\ =>\\ a\\ ≤\\ b\\ ∧\\ a\\ ≠\\ b⟩', 'instance\\ :\\ LT\\ F\\ :=\\ ⟨fun\\ a\\ b\\ =>\\ a\\ ≤\\ b\\ ∧\\ a\\ ≠\\ b⟩', 1, 1, 'LT', 1, 'c2-LT'),
    (ORDER, 'instance\\ :\\ LT\\ F\\ :=\\ ⟨fun\\ a\\ b\\ =>\\ a\\ ≤\\ b\\ ∧\\ a\\ ≠\\ b⟩', 'instance\\ :\\ LT\\ F\\ :=\\ ⟨fun\\ a\\ b\\ =>\\ a\\ ≤\\ b\\ ∧\\ a\\ ≠\\ b⟩', 1, 1, 'a', 1, 'c2-a'),
    (ORDER, 'instance\\ :\\ LT\\ F\\ :=\\ ⟨fun\\ a\\ b\\ =>\\ a\\ ≤\\ b\\ ∧\\ a\\ ≠\\ b⟩', 'instance\\ :\\ LT\\ F\\ :=\\ ⟨fun\\ a\\ b\\ =>\\ a\\ ≤\\ b\\ ∧\\ a\\ ≠\\ b⟩', 1, 1, 'b', 1, 'c2-b'),
    (ORDER, 'theorem\\ le_of_lt\\ \\{a\\ b\\ :\\ F\\}\\ \\(h\\ :\\ a\\ <\\ b\\)\\ :\\ a\\ ≤\\ b\\ :=\\ h\\.left', 'theorem\\ le_of_lt\\ \\{a\\ b\\ :\\ F\\}\\ \\(h\\ :\\ a\\ <\\ b\\)\\ :\\ a\\ ≤\\ b\\ :=\\ h\\.left', 1, 1, 'a', 1, 'c2-la'),
    (ORDER, 'theorem\\ le_of_lt\\ \\{a\\ b\\ :\\ F\\}\\ \\(h\\ :\\ a\\ <\\ b\\)\\ :\\ a\\ ≤\\ b\\ :=\\ h\\.left', 'theorem\\ le_of_lt\\ \\{a\\ b\\ :\\ F\\}\\ \\(h\\ :\\ a\\ <\\ b\\)\\ :\\ a\\ ≤\\ b\\ :=\\ h\\.left', 1, 1, 'b', 1, 'c2-lb'),
    (ORDER, 'theorem\\ le_of_lt\\ \\{a\\ b\\ :\\ F\\}\\ \\(h\\ :\\ a\\ <\\ b\\)\\ :\\ a\\ ≤\\ b\\ :=\\ h\\.left', 'theorem\\ le_of_lt\\ \\{a\\ b\\ :\\ F\\}\\ \\(h\\ :\\ a\\ <\\ b\\)\\ :\\ a\\ ≤\\ b\\ :=\\ h\\.left', 1, 1, 'h', 1, 'c2-lh'),
    (ORDER, 'theorem\\ lt_irrefl\\ \\(a\\ :\\ F\\)\\ :\\ ¬\\ a\\ <\\ a\\ :=\\ fun\\ h\\ =>\\ h\\.right\\ rfl', 'theorem\\ lt_irrefl\\ \\(a\\ :\\ F\\)\\ :\\ ¬\\ a\\ <\\ a\\ :=\\ fun\\ h\\ =>\\ h\\.right\\ rfl', 1, 1, 'a', 1, 'c2-ia'),
    (ORDER, 'theorem\\ lt_irrefl\\ \\(a\\ :\\ F\\)\\ :\\ ¬\\ a\\ <\\ a\\ :=\\ fun\\ h\\ =>\\ h\\.right\\ rfl', 'theorem\\ lt_irrefl\\ \\(a\\ :\\ F\\)\\ :\\ ¬\\ a\\ <\\ a\\ :=\\ fun\\ h\\ =>\\ h\\.right\\ rfl', 1, 1, 'h', 1, 'c2-ih'),
    (ORDER, 'theorem\\ zero_lt_one\\ :\\ \\(0\\ :\\ F\\)\\ <\\ 1\\ :=', 'theorem\\ zero_lt_one\\ :\\ \\(0\\ :\\ F\\)\\ <\\ 1\\ :=', 1, 1, 'F', 1, 'c2-F'),
    (ORDER, 'theorem\\ add_le_add_right\\ \\{a\\ b\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ b\\)\\ \\(c\\ :\\ F\\)\\ :\\ a\\ \\+\\ c\\ ≤\\ b\\ \\+\\ c\\ :=\\ by', 'theorem\\ add_le_add_right\\ \\{a\\ b\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ b\\)\\ \\(c\\ :\\ F\\)\\ :\\ a\\ \\+\\ c\\ ≤\\ b\\ \\+\\ c\\ :=\\ by', 1, 1, 'a', 1, 'c2-ra'),
    (ORDER, 'theorem\\ add_le_add_right\\ \\{a\\ b\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ b\\)\\ \\(c\\ :\\ F\\)\\ :\\ a\\ \\+\\ c\\ ≤\\ b\\ \\+\\ c\\ :=\\ by', 'theorem\\ add_le_add_right\\ \\{a\\ b\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ b\\)\\ \\(c\\ :\\ F\\)\\ :\\ a\\ \\+\\ c\\ ≤\\ b\\ \\+\\ c\\ :=\\ by', 1, 1, 'b', 1, 'c2-rb'),
    (ORDER, 'theorem\\ add_le_add_right\\ \\{a\\ b\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ b\\)\\ \\(c\\ :\\ F\\)\\ :\\ a\\ \\+\\ c\\ ≤\\ b\\ \\+\\ c\\ :=\\ by', 'theorem\\ add_le_add_right\\ \\{a\\ b\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ b\\)\\ \\(c\\ :\\ F\\)\\ :\\ a\\ \\+\\ c\\ ≤\\ b\\ \\+\\ c\\ :=\\ by', 1, 1, 'h', 1, 'c2-rh'),
    (ORDER, 'theorem\\ add_le_add_right\\ \\{a\\ b\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ b\\)\\ \\(c\\ :\\ F\\)\\ :\\ a\\ \\+\\ c\\ ≤\\ b\\ \\+\\ c\\ :=\\ by', 'theorem\\ add_le_add_right\\ \\{a\\ b\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ b\\)\\ \\(c\\ :\\ F\\)\\ :\\ a\\ \\+\\ c\\ ≤\\ b\\ \\+\\ c\\ :=\\ by', 1, 1, 'c', 1, 'c2-rc'),
    (ORDER, 'theorem\\ neg_nonneg\\ \\{a\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ 0\\)\\ :\\ 0\\ ≤\\ \\-a\\ :=\\ by', 'theorem\\ neg_nonneg\\ \\{a\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ 0\\)\\ :\\ 0\\ ≤\\ \\-a\\ :=\\ by', 1, 1, 'a', 1, 'c2-na'),
    (ORDER, 'theorem\\ neg_nonneg\\ \\{a\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ 0\\)\\ :\\ 0\\ ≤\\ \\-a\\ :=\\ by', 'theorem\\ neg_nonneg\\ \\{a\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ 0\\)\\ :\\ 0\\ ≤\\ \\-a\\ :=\\ by', 1, 1, 'h', 1, 'c2-nh'),
    (ORDER, 'theorem\\ mul_le_mul_right\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ b\\)\\ \\(hc\\ :\\ 0\\ ≤\\ c\\)\\ :\\ a\\ \\*\\ c\\ ≤\\ b\\ \\*\\ c\\ :=\\ by', 'theorem\\ mul_le_mul_right\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ b\\)\\ \\(hc\\ :\\ 0\\ ≤\\ c\\)\\ :\\ a\\ \\*\\ c\\ ≤\\ b\\ \\*\\ c\\ :=\\ by', 1, 1, 'a', 1, 'c2-ma'),
    (ORDER, 'theorem\\ mul_le_mul_right\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ b\\)\\ \\(hc\\ :\\ 0\\ ≤\\ c\\)\\ :\\ a\\ \\*\\ c\\ ≤\\ b\\ \\*\\ c\\ :=\\ by', 'theorem\\ mul_le_mul_right\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ b\\)\\ \\(hc\\ :\\ 0\\ ≤\\ c\\)\\ :\\ a\\ \\*\\ c\\ ≤\\ b\\ \\*\\ c\\ :=\\ by', 1, 1, 'b', 1, 'c2-mb'),
    (ORDER, 'theorem\\ mul_le_mul_right\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ b\\)\\ \\(hc\\ :\\ 0\\ ≤\\ c\\)\\ :\\ a\\ \\*\\ c\\ ≤\\ b\\ \\*\\ c\\ :=\\ by', 'theorem\\ mul_le_mul_right\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ b\\)\\ \\(hc\\ :\\ 0\\ ≤\\ c\\)\\ :\\ a\\ \\*\\ c\\ ≤\\ b\\ \\*\\ c\\ :=\\ by', 1, 1, 'c', 1, 'c2-mc'),
    (ORDER, 'theorem\\ mul_le_mul_right\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ b\\)\\ \\(hc\\ :\\ 0\\ ≤\\ c\\)\\ :\\ a\\ \\*\\ c\\ ≤\\ b\\ \\*\\ c\\ :=\\ by', 'theorem\\ mul_le_mul_right\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ b\\)\\ \\(hc\\ :\\ 0\\ ≤\\ c\\)\\ :\\ a\\ \\*\\ c\\ ≤\\ b\\ \\*\\ c\\ :=\\ by', 1, 1, 'h', 1, 'c2-mh'),
    (ORDER, 'theorem\\ mul_le_mul_right\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ b\\)\\ \\(hc\\ :\\ 0\\ ≤\\ c\\)\\ :\\ a\\ \\*\\ c\\ ≤\\ b\\ \\*\\ c\\ :=\\ by', 'theorem\\ mul_le_mul_right\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(h\\ :\\ a\\ ≤\\ b\\)\\ \\(hc\\ :\\ 0\\ ≤\\ c\\)\\ :\\ a\\ \\*\\ c\\ ≤\\ b\\ \\*\\ c\\ :=\\ by', 1, 1, 'hc', 1, 'c2-mhc'),
    (ORDER, 'theorem\\ mul_nonneg\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ ≤\\ a\\)\\ \\(hb\\ :\\ 0\\ ≤\\ b\\)\\ :\\ 0\\ ≤\\ a\\ \\*\\ b\\ :=\\ by', 'theorem\\ mul_nonneg\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ ≤\\ a\\)\\ \\(hb\\ :\\ 0\\ ≤\\ b\\)\\ :\\ 0\\ ≤\\ a\\ \\*\\ b\\ :=\\ by', 1, 1, 'a', 1, 'c2-nna'),
    (ORDER, 'theorem\\ mul_nonneg\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ ≤\\ a\\)\\ \\(hb\\ :\\ 0\\ ≤\\ b\\)\\ :\\ 0\\ ≤\\ a\\ \\*\\ b\\ :=\\ by', 'theorem\\ mul_nonneg\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ ≤\\ a\\)\\ \\(hb\\ :\\ 0\\ ≤\\ b\\)\\ :\\ 0\\ ≤\\ a\\ \\*\\ b\\ :=\\ by', 1, 1, 'b', 1, 'c2-nnb'),
    (ORDER, 'theorem\\ mul_nonneg\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ ≤\\ a\\)\\ \\(hb\\ :\\ 0\\ ≤\\ b\\)\\ :\\ 0\\ ≤\\ a\\ \\*\\ b\\ :=\\ by', 'theorem\\ mul_nonneg\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ ≤\\ a\\)\\ \\(hb\\ :\\ 0\\ ≤\\ b\\)\\ :\\ 0\\ ≤\\ a\\ \\*\\ b\\ :=\\ by', 1, 1, 'ha', 1, 'c2-nnha'),
    (ORDER, 'theorem\\ mul_nonneg\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ ≤\\ a\\)\\ \\(hb\\ :\\ 0\\ ≤\\ b\\)\\ :\\ 0\\ ≤\\ a\\ \\*\\ b\\ :=\\ by', 'theorem\\ mul_nonneg\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ ≤\\ a\\)\\ \\(hb\\ :\\ 0\\ ≤\\ b\\)\\ :\\ 0\\ ≤\\ a\\ \\*\\ b\\ :=\\ by', 1, 1, 'hb', 1, 'c2-nnhb'),
    (ORDER, 'theorem\\ mul_pos\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ <\\ a\\)\\ \\(hb\\ :\\ 0\\ <\\ b\\)\\ :\\ 0\\ <\\ a\\ \\*\\ b\\ :=\\ by', 'theorem\\ mul_pos\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ <\\ a\\)\\ \\(hb\\ :\\ 0\\ <\\ b\\)\\ :\\ 0\\ <\\ a\\ \\*\\ b\\ :=\\ by', 1, 1, 'a', 1, 'c2-pa'),
    (ORDER, 'theorem\\ mul_pos\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ <\\ a\\)\\ \\(hb\\ :\\ 0\\ <\\ b\\)\\ :\\ 0\\ <\\ a\\ \\*\\ b\\ :=\\ by', 'theorem\\ mul_pos\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ <\\ a\\)\\ \\(hb\\ :\\ 0\\ <\\ b\\)\\ :\\ 0\\ <\\ a\\ \\*\\ b\\ :=\\ by', 1, 1, 'b', 1, 'c2-pb'),
    (ORDER, 'theorem\\ mul_pos\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ <\\ a\\)\\ \\(hb\\ :\\ 0\\ <\\ b\\)\\ :\\ 0\\ <\\ a\\ \\*\\ b\\ :=\\ by', 'theorem\\ mul_pos\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ <\\ a\\)\\ \\(hb\\ :\\ 0\\ <\\ b\\)\\ :\\ 0\\ <\\ a\\ \\*\\ b\\ :=\\ by', 1, 1, 'ha', 1, 'c2-pha'),
    (ORDER, 'theorem\\ mul_pos\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ <\\ a\\)\\ \\(hb\\ :\\ 0\\ <\\ b\\)\\ :\\ 0\\ <\\ a\\ \\*\\ b\\ :=\\ by', 'theorem\\ mul_pos\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ <\\ a\\)\\ \\(hb\\ :\\ 0\\ <\\ b\\)\\ :\\ 0\\ <\\ a\\ \\*\\ b\\ :=\\ by', 1, 1, 'hb', 1, 'c2-phb'),
    (ORDER, 'theorem\\ add_nonneg\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ ≤\\ a\\)\\ \\(hb\\ :\\ 0\\ ≤\\ b\\)\\ :\\ 0\\ ≤\\ a\\ \\+\\ b\\ :=\\ by', 'theorem\\ add_nonneg\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ ≤\\ a\\)\\ \\(hb\\ :\\ 0\\ ≤\\ b\\)\\ :\\ 0\\ ≤\\ a\\ \\+\\ b\\ :=\\ by', 1, 1, 'a', 1, 'c2-qa'),
    (ORDER, 'theorem\\ add_nonneg\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ ≤\\ a\\)\\ \\(hb\\ :\\ 0\\ ≤\\ b\\)\\ :\\ 0\\ ≤\\ a\\ \\+\\ b\\ :=\\ by', 'theorem\\ add_nonneg\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ ≤\\ a\\)\\ \\(hb\\ :\\ 0\\ ≤\\ b\\)\\ :\\ 0\\ ≤\\ a\\ \\+\\ b\\ :=\\ by', 1, 1, 'b', 1, 'c2-qb'),
    (ORDER, 'theorem\\ add_nonneg\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ ≤\\ a\\)\\ \\(hb\\ :\\ 0\\ ≤\\ b\\)\\ :\\ 0\\ ≤\\ a\\ \\+\\ b\\ :=\\ by', 'theorem\\ add_nonneg\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ ≤\\ a\\)\\ \\(hb\\ :\\ 0\\ ≤\\ b\\)\\ :\\ 0\\ ≤\\ a\\ \\+\\ b\\ :=\\ by', 1, 1, 'ha', 1, 'c2-qha'),
    (ORDER, 'theorem\\ add_nonneg\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ ≤\\ a\\)\\ \\(hb\\ :\\ 0\\ ≤\\ b\\)\\ :\\ 0\\ ≤\\ a\\ \\+\\ b\\ :=\\ by', 'theorem\\ add_nonneg\\ \\{a\\ b\\ :\\ F\\}\\ \\(ha\\ :\\ 0\\ ≤\\ a\\)\\ \\(hb\\ :\\ 0\\ ≤\\ b\\)\\ :\\ 0\\ ≤\\ a\\ \\+\\ b\\ :=\\ by', 1, 1, 'hb', 1, 'c2-qhb'),
])

mblk('c_sq', [
    (ORDER, ('/\\-\\-\\ 兩倍為零則為零（有序域版）。\\ \\-/', '/\\-\\-\\ 兩倍為零則為零（有序域版）。\\ \\-/', 1, 1), ('\\ \\ \\ \\ exact\\ h2', '\\ \\ \\ \\ exact\\ h2', 1, 1)),
], [
    (ORDER, 'theorem\\ eq_zero_of_add_self\\ \\{a\\ :\\ F\\}\\ \\(h\\ :\\ a\\ \\+\\ a\\ =\\ 0\\)\\ :\\ a\\ =\\ 0\\ :=\\ by', 'theorem\\ eq_zero_of_add_self\\ \\{a\\ :\\ F\\}\\ \\(h\\ :\\ a\\ \\+\\ a\\ =\\ 0\\)\\ :\\ a\\ =\\ 0\\ :=\\ by', 1, 1, 'a', 1, 'c3-a'),
    (ORDER, 'theorem\\ eq_zero_of_add_self\\ \\{a\\ :\\ F\\}\\ \\(h\\ :\\ a\\ \\+\\ a\\ =\\ 0\\)\\ :\\ a\\ =\\ 0\\ :=\\ by', 'theorem\\ eq_zero_of_add_self\\ \\{a\\ :\\ F\\}\\ \\(h\\ :\\ a\\ \\+\\ a\\ =\\ 0\\)\\ :\\ a\\ =\\ 0\\ :=\\ by', 1, 1, 'h', 1, 'c3-h'),
    (ORDER, '\\ \\ \\ \\ inv\\ \\(\\(1\\ \\+\\ 1\\ :\\ F\\)\\)\\ \\+\\ inv\\ \\(\\(1\\ \\+\\ 1\\ :\\ F\\)\\)\\ =\\ \\(1\\ :\\ F\\)\\ :=\\ by', '\\ \\ \\ \\ inv\\ \\(\\(1\\ \\+\\ 1\\ :\\ F\\)\\)\\ \\+\\ inv\\ \\(\\(1\\ \\+\\ 1\\ :\\ F\\)\\)\\ =\\ \\(1\\ :\\ F\\)\\ :=\\ by', 1, 1, 'F', 1, 'c3-F'),
    (ORDER, 'theorem\\ sq_nonneg\\ \\(a\\ :\\ F\\)\\ :\\ 0\\ ≤\\ a\\ \\*\\ a\\ :=\\ by', 'theorem\\ sq_nonneg\\ \\(a\\ :\\ F\\)\\ :\\ 0\\ ≤\\ a\\ \\*\\ a\\ :=\\ by', 1, 1, 'a', 1, 'c3-sa'),
    (ORDER, 'theorem\\ sq_nonneg\\ \\(a\\ :\\ F\\)\\ :\\ 0\\ ≤\\ a\\ \\*\\ a\\ :=\\ by', 'theorem\\ sq_nonneg\\ \\(a\\ :\\ F\\)\\ :\\ 0\\ ≤\\ a\\ \\*\\ a\\ :=\\ by', 1, 1, 'F', 1, 'c3-sF'),
    (ORDER, '\\ \\ \\ \\ have\\ h1\\ :=\\ mul_le_mul_left\\ h\\ a\\ h', '\\ \\ \\|\\ inl\\ h\\ =>', -1, 1, 'h', 1, 'c3-sqh'),
])

mblk('c_nc', [
    (REAL, ('section\\ NatCast', 'section\\ NatCast', 1, 1), ('\\ \\ exact\\ inv_half_add_half', '\\ \\ exact\\ inv_half_add_half', 1, 1)),
], [
    (REAL, 'theorem\\ natCast_nonneg\\ \\(n\\ :\\ Nat\\)\\ :\\ 0\\ ≤\\ natCast\\ n\\ :=\\ by', 'theorem\\ natCast_nonneg\\ \\(n\\ :\\ Nat\\)\\ :\\ 0\\ ≤\\ natCast\\ n\\ :=\\ by', 1, 1, 'n', 1, 'c4-n'),
    (REAL, 'theorem\\ natCast_pos\\ \\(n\\ :\\ Nat\\)\\ \\(h\\ :\\ 0\\ <\\ n\\)\\ :\\ 0\\ <\\ natCast\\ n\\ :=\\ by', 'theorem\\ natCast_pos\\ \\(n\\ :\\ Nat\\)\\ \\(h\\ :\\ 0\\ <\\ n\\)\\ :\\ 0\\ <\\ natCast\\ n\\ :=\\ by', 1, 1, 'n', 1, 'c4-pn'),
    (REAL, 'theorem\\ natCast_pos\\ \\(n\\ :\\ Nat\\)\\ \\(h\\ :\\ 0\\ <\\ n\\)\\ :\\ 0\\ <\\ natCast\\ n\\ :=\\ by', 'theorem\\ natCast_pos\\ \\(n\\ :\\ Nat\\)\\ \\(h\\ :\\ 0\\ <\\ n\\)\\ :\\ 0\\ <\\ natCast\\ n\\ :=\\ by', 1, 1, 'h', 1, 'c4-ph'),
    (REAL, 'theorem\\ natCast_add\\ \\(m\\ n\\ :\\ Nat\\)\\ :\\ natCast\\ \\(m\\ \\+\\ n\\)\\ =\\ natCast\\ m\\ \\+\\ natCast\\ n\\ :=\\ by', 'theorem\\ natCast_add\\ \\(m\\ n\\ :\\ Nat\\)\\ :\\ natCast\\ \\(m\\ \\+\\ n\\)\\ =\\ natCast\\ m\\ \\+\\ natCast\\ n\\ :=\\ by', 1, 1, 'm', 1, 'c4-m'),
    (REAL, 'theorem\\ natCast_add\\ \\(m\\ n\\ :\\ Nat\\)\\ :\\ natCast\\ \\(m\\ \\+\\ n\\)\\ =\\ natCast\\ m\\ \\+\\ natCast\\ n\\ :=\\ by', 'theorem\\ natCast_add\\ \\(m\\ n\\ :\\ Nat\\)\\ :\\ natCast\\ \\(m\\ \\+\\ n\\)\\ =\\ natCast\\ m\\ \\+\\ natCast\\ n\\ :=\\ by', 1, 1, 'n', 1, 'c4-n2'),
    (REAL, 'theorem\\ natCast_mul\\ \\(m\\ n\\ :\\ Nat\\)\\ :\\ natCast\\ \\(m\\ \\*\\ n\\)\\ =\\ natCast\\ m\\ \\*\\ natCast\\ n\\ :=\\ by', 'theorem\\ natCast_mul\\ \\(m\\ n\\ :\\ Nat\\)\\ :\\ natCast\\ \\(m\\ \\*\\ n\\)\\ =\\ natCast\\ m\\ \\*\\ natCast\\ n\\ :=\\ by', 1, 1, 'm', 1, 'c4-mm'),
    (REAL, 'theorem\\ natCast_mul\\ \\(m\\ n\\ :\\ Nat\\)\\ :\\ natCast\\ \\(m\\ \\*\\ n\\)\\ =\\ natCast\\ m\\ \\*\\ natCast\\ n\\ :=\\ by', 'theorem\\ natCast_mul\\ \\(m\\ n\\ :\\ Nat\\)\\ :\\ natCast\\ \\(m\\ \\*\\ n\\)\\ =\\ natCast\\ m\\ \\*\\ natCast\\ n\\ :=\\ by', 1, 1, 'n', 1, 'c4-nn'),
    (REAL, 'theorem\\ natCast_le_natCast\\ \\{m\\ n\\ :\\ Nat\\}\\ \\(h\\ :\\ m\\ ≤\\ n\\)\\ :\\ natCast\\ m\\ ≤\\ natCast\\ n\\ :=\\ by', 'theorem\\ natCast_le_natCast\\ \\{m\\ n\\ :\\ Nat\\}\\ \\(h\\ :\\ m\\ ≤\\ n\\)\\ :\\ natCast\\ m\\ ≤\\ natCast\\ n\\ :=\\ by', 1, 1, 'm', 1, 'c4-km'),
    (REAL, 'theorem\\ natCast_le_natCast\\ \\{m\\ n\\ :\\ Nat\\}\\ \\(h\\ :\\ m\\ ≤\\ n\\)\\ :\\ natCast\\ m\\ ≤\\ natCast\\ n\\ :=\\ by', 'theorem\\ natCast_le_natCast\\ \\{m\\ n\\ :\\ Nat\\}\\ \\(h\\ :\\ m\\ ≤\\ n\\)\\ :\\ natCast\\ m\\ ≤\\ natCast\\ n\\ :=\\ by', 1, 1, 'n', 1, 'c4-kn'),
    (REAL, 'theorem\\ natCast_le_natCast\\ \\{m\\ n\\ :\\ Nat\\}\\ \\(h\\ :\\ m\\ ≤\\ n\\)\\ :\\ natCast\\ m\\ ≤\\ natCast\\ n\\ :=\\ by', 'theorem\\ natCast_le_natCast\\ \\{m\\ n\\ :\\ Nat\\}\\ \\(h\\ :\\ m\\ ≤\\ n\\)\\ :\\ natCast\\ m\\ ≤\\ natCast\\ n\\ :=\\ by', 1, 1, 'h', 1, 'c4-kh'),
    (REAL, 'theorem\\ natCast_inj\\ \\{m\\ n\\ :\\ Nat\\}\\ \\(h\\ :\\ natCast\\ m\\ =\\ natCast\\ n\\)\\ :\\ m\\ =\\ n\\ :=\\ by', 'theorem\\ natCast_inj\\ \\{m\\ n\\ :\\ Nat\\}\\ \\(h\\ :\\ natCast\\ m\\ =\\ natCast\\ n\\)\\ :\\ m\\ =\\ n\\ :=\\ by', 1, 1, 'm', 1, 'c4-im'),
    (REAL, 'theorem\\ natCast_inj\\ \\{m\\ n\\ :\\ Nat\\}\\ \\(h\\ :\\ natCast\\ m\\ =\\ natCast\\ n\\)\\ :\\ m\\ =\\ n\\ :=\\ by', 'theorem\\ natCast_inj\\ \\{m\\ n\\ :\\ Nat\\}\\ \\(h\\ :\\ natCast\\ m\\ =\\ natCast\\ n\\)\\ :\\ m\\ =\\ n\\ :=\\ by', 1, 1, 'n', 1, 'c4-in'),
    (REAL, 'theorem\\ natCast_inj\\ \\{m\\ n\\ :\\ Nat\\}\\ \\(h\\ :\\ natCast\\ m\\ =\\ natCast\\ n\\)\\ :\\ m\\ =\\ n\\ :=\\ by', 'theorem\\ natCast_inj\\ \\{m\\ n\\ :\\ Nat\\}\\ \\(h\\ :\\ natCast\\ m\\ =\\ natCast\\ n\\)\\ :\\ m\\ =\\ n\\ :=\\ by', 1, 1, 'h', 1, 'c4-ih'),
    (REAL, 'theorem\\ natCast_one\\ :\\ natCast\\ 1\\ =\\ 1\\ :=\\ by', 'theorem\\ natCast_one\\ :\\ natCast\\ 1\\ =\\ 1\\ :=\\ by', 1, 1, 'natCast', 1, 'c4-one'),
    (REAL, 'theorem\\ inv_natCast_pair\\ :\\ inv\\ \\(natCast\\ 2\\)\\ \\+\\ inv\\ \\(natCast\\ 2\\)\\ =\\ 1\\ :=\\ by', 'theorem\\ inv_natCast_pair\\ :\\ inv\\ \\(natCast\\ 2\\)\\ \\+\\ inv\\ \\(natCast\\ 2\\)\\ =\\ 1\\ :=\\ by', 1, 1, 'natCast', 1, 'c4-pair'),
])

mblk('c_arch', [
    (REAL, ('section\\ Archimedean', 'section\\ Archimedean', 1, 1), ('end\\ Archimedean', 'end\\ Archimedean', 1, 1)),
], [
    (REAL, 'theorem\\ archimedean\\ \\(x\\ :\\ Real\\)\\ :\\ ∃\\ n\\ :\\ Nat,\\ x\\ <\\ natCast\\ n\\ :=\\ by', 'theorem\\ archimedean\\ \\(x\\ :\\ Real\\)\\ :\\ ∃\\ n\\ :\\ Nat,\\ x\\ <\\ natCast\\ n\\ :=\\ by', 1, 1, 'x', 1, 'c5-x'),
    (REAL, '\\ \\ \\ \\ have\\ h0\\ :\\ 0\\ ≤\\ x\\ :=\\ h', '\\ \\ \\ \\ have\\ h0\\ :\\ 0\\ ≤\\ x\\ :=\\ h', 1, 1, 'h0', 1, 'c5-h0'),
    (REAL, '\\ \\ \\ \\ cases\\ completeness\\ \\(fun\\ y\\ =>\\ ∃\\ n\\ :\\ Nat,\\ y\\ =\\ natCast\\ n\\ ∧\\ y\\ ≤\\ x\\)', '\\ \\ \\ \\ cases\\ completeness\\ \\(fun\\ y\\ =>\\ ∃\\ n\\ :\\ Nat,\\ y\\ =\\ natCast\\ n\\ ∧\\ y\\ ≤\\ x\\)', 1, 1, 'completeness', 1, 'c5-comp'),
    (REAL, '\\ \\ \\ \\ \\|\\ intro\\ L\\ hL\\ =>', '\\ \\ \\ \\ \\|\\ intro\\ L\\ hL\\ =>', 1, 1, 'L', 1, 'c5-L'),
    (REAL, '\\ \\ \\ \\ \\ \\ \\ \\ refine\\ hL\\.right\\ x\\ \\?_', '\\ \\ \\ \\ \\ \\ \\ \\ refine\\ hL\\.right\\ x\\ \\?_', 1, 1, 'hL', 1, 'c5-hL'),
    (REAL, '\\ \\ \\ \\ \\ \\ have\\ h1\\ :\\ L\\ \\-\\ 1\\ ≤\\ L\\ :=\\ by', '\\ \\ \\ \\ \\ \\ have\\ h1\\ :\\ L\\ \\-\\ 1\\ ≤\\ L\\ :=\\ by', 1, 1, 'h1', 1, 'c5-h1'),
    (REAL, '\\ \\ \\ \\ \\ \\ have\\ hLt\\ :\\ L\\ \\-\\ 1\\ <\\ L\\ :=\\ by', '\\ \\ \\ \\ \\ \\ have\\ hLt\\ :\\ L\\ \\-\\ 1\\ <\\ L\\ :=\\ by', 1, 1, 'hLt', 1, 'c5-hLt'),
    (REAL, '\\ \\ \\ \\ \\ \\ have\\ hnotub\\ :\\ ¬\\ ∀\\ y\\ ∈\\ \\(fun\\ y\\ =>\\ ∃\\ n\\ :\\ Nat,\\ y\\ =\\ natCast\\ n\\ ∧\\ y\\ ≤\\ x\\),\\ y\\ ≤\\ L\\ \\-\\ 1\\ :=', '\\ \\ \\ \\ \\ \\ have\\ hnotub\\ :\\ ¬\\ ∀\\ y\\ ∈\\ \\(fun\\ y\\ =>\\ ∃\\ n\\ :\\ Nat,\\ y\\ =\\ natCast\\ n\\ ∧\\ y\\ ≤\\ x\\),\\ y\\ ≤\\ L\\ \\-\\ 1\\ :=', 1, 1, 'hnotub', 1, 'c5-hnotub'),
    (REAL, '\\ \\ \\ \\ \\ \\ have\\ hex\\ :=\\ not_forall\\.mp\\ hnotub', '\\ \\ \\ \\ \\ \\ have\\ hex\\ :=\\ not_forall\\.mp\\ hnotub', 1, 1, 'hex', 1, 'c5-hex'),
    (REAL, '\\ \\ \\ \\ \\ \\ \\|\\ intro\\ y\\ hy\\ =>', '\\ \\ \\ \\ \\ \\ \\|\\ intro\\ y\\ hy\\ =>', 1, 1, 'y', 1, 'c5-y'),
    (REAL, '\\ \\ \\ \\ \\ \\ \\ \\ have\\ hyS\\ :\\ ∃\\ n\\ :\\ Nat,\\ y\\ =\\ natCast\\ n\\ ∧\\ y\\ ≤\\ x\\ :=\\ \\(not_imp\\.mp\\ hy\\)\\.left', '\\ \\ \\ \\ \\ \\ \\ \\ have\\ hyS\\ :\\ ∃\\ n\\ :\\ Nat,\\ y\\ =\\ natCast\\ n\\ ∧\\ y\\ ≤\\ x\\ :=\\ \\(not_imp\\.mp\\ hy\\)\\.left', 1, 1, 'hyS', 1, 'c5-hyS'),
    (REAL, '\\ \\ \\ \\ \\ \\ \\ \\ have\\ hny\\ :\\ ¬\\ \\(y\\ ≤\\ L\\ \\-\\ 1\\)\\ :=\\ \\(not_imp\\.mp\\ hy\\)\\.right', '\\ \\ \\ \\ \\ \\ \\ \\ have\\ hny\\ :\\ ¬\\ \\(y\\ ≤\\ L\\ \\-\\ 1\\)\\ :=\\ \\(not_imp\\.mp\\ hy\\)\\.right', 1, 1, 'hny', 1, 'c5-hny'),
    (REAL, '\\ \\ \\ \\ \\ \\ \\ \\ \\ \\ have\\ hup\\ :\\ L\\ <\\ natCast\\ \\(n\\ \\+\\ 1\\)\\ :=\\ by', '\\ \\ \\ \\ \\ \\ \\ \\ \\|\\ intro\\ n\\ hn\\ =>', -1, 1, 'n', 1, 'c5-n'),
    (REAL, '\\ \\ \\ \\ \\ \\ \\ \\ \\ \\ have\\ hup\\ :\\ L\\ <\\ natCast\\ \\(n\\ \\+\\ 1\\)\\ :=\\ by', '\\ \\ \\ \\ \\ \\ \\ \\ \\ \\ have\\ hup\\ :\\ L\\ <\\ natCast\\ \\(n\\ \\+\\ 1\\)\\ :=\\ by', 1, 1, 'hup', 1, 'c5-hup'),
    (REAL, '\\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ cases\\ em\\ \\(x\\ =\\ natCast\\ \\(n\\ \\+\\ 1\\)\\)\\ with', '\\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ cases\\ em\\ \\(x\\ =\\ natCast\\ \\(n\\ \\+\\ 1\\)\\)\\ with', 1, 1, 'em', 1, 'c5-em'),
    (REAL, '\\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ have\\ hx\\ :\\ x\\ \\+\\ 1\\ =\\ natCast\\ \\(n\\ \\+\\ 2\\)\\ :=\\ by', '\\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ have\\ hx\\ :\\ x\\ \\+\\ 1\\ =\\ natCast\\ \\(n\\ \\+\\ 2\\)\\ :=\\ by', 1, 1, 'hx', 1, 'c5-hx'),
    (REAL, '\\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ exact\\ lt_add_one\\ x', '\\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ exact\\ lt_add_one\\ x', 1, 1, 'lt_add_one', 1, 'c5-lao'),
    (REAL, "\\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\|\\ inl\\ heq'\\ =>", "\\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\|\\ inl\\ heq'\\ =>", 1, 1, "heq'", 1, 'c5-heq'),
])

mblk('c_sup', [
    (ORDER, ('/\\-\\-\\ 減去正數嚴格變小。\\ \\-/', 'variable\\ \\{F\\ :\\ Type\\}\\ \\[LinearOrderedField\\ F\\]', -1, 1), ('/\\-!\\ \\#\\#\\ 序輔助引理（√2\\ 前置）\\ \\-/', 'end\\ LinearOrderedField', -1, 1)),
    (REAL, ('/\\-\\-\\ \\*\\*上確界刻劃\\*\\*：若\\ `L`\\ 是非空有上界集合\\ `s`\\ 的最小上界，則對任意', '/\\-\\-\\ \\*\\*上確界刻劃\\*\\*：若\\ `L`\\ 是非空有上界集合\\ `s`\\ 的最小上界，則對任意', 1, 1), ('\\ \\ \\ \\ \\(LinearOrderedField\\.le_antisymm\\ _\\ _\\ hcon2\\ \\(LinearOrderedField\\.sub_lt_self\\ hε\\)\\.left\\)\\.symm', '\\ \\ \\ \\ \\(LinearOrderedField\\.le_antisymm\\ _\\ _\\ hcon2\\ \\(LinearOrderedField\\.sub_lt_self\\ hε\\)\\.left\\)\\.symm', 1, 1)),
], [
    (ORDER, 'theorem\\ sub_lt_self\\ \\{a\\ ε\\ :\\ F\\}\\ \\(hε\\ :\\ 0\\ <\\ ε\\)\\ :\\ a\\ \\-\\ ε\\ <\\ a\\ :=\\ by', 'theorem\\ sub_lt_self\\ \\{a\\ ε\\ :\\ F\\}\\ \\(hε\\ :\\ 0\\ <\\ ε\\)\\ :\\ a\\ \\-\\ ε\\ <\\ a\\ :=\\ by', 1, 1, 'a', 1, 'c6-a'),
    (ORDER, 'theorem\\ sub_lt_self\\ \\{a\\ ε\\ :\\ F\\}\\ \\(hε\\ :\\ 0\\ <\\ ε\\)\\ :\\ a\\ \\-\\ ε\\ <\\ a\\ :=\\ by', 'theorem\\ sub_lt_self\\ \\{a\\ ε\\ :\\ F\\}\\ \\(hε\\ :\\ 0\\ <\\ ε\\)\\ :\\ a\\ \\-\\ ε\\ <\\ a\\ :=\\ by', 1, 1, 'ε', 1, 'c6-eps'),
    (ORDER, 'theorem\\ sub_lt_self\\ \\{a\\ ε\\ :\\ F\\}\\ \\(hε\\ :\\ 0\\ <\\ ε\\)\\ :\\ a\\ \\-\\ ε\\ <\\ a\\ :=\\ by', 'theorem\\ sub_lt_self\\ \\{a\\ ε\\ :\\ F\\}\\ \\(hε\\ :\\ 0\\ <\\ ε\\)\\ :\\ a\\ \\-\\ ε\\ <\\ a\\ :=\\ by', 1, 1, 'hε', 1, 'c6-heps'),
    (REAL, 'theorem\\ exists_lt_of_sup\\ \\{s\\ :\\ Set\\ Real\\}\\ \\{L\\ ε\\ :\\ Real\\}\\ \\(hε\\ :\\ 0\\ <\\ ε\\)', 'theorem\\ exists_lt_of_sup\\ \\{s\\ :\\ Set\\ Real\\}\\ \\{L\\ ε\\ :\\ Real\\}\\ \\(hε\\ :\\ 0\\ <\\ ε\\)', 1, 1, 's', 1, 'c6-s'),
    (REAL, 'theorem\\ exists_lt_of_sup\\ \\{s\\ :\\ Set\\ Real\\}\\ \\{L\\ ε\\ :\\ Real\\}\\ \\(hε\\ :\\ 0\\ <\\ ε\\)', 'theorem\\ exists_lt_of_sup\\ \\{s\\ :\\ Set\\ Real\\}\\ \\{L\\ ε\\ :\\ Real\\}\\ \\(hε\\ :\\ 0\\ <\\ ε\\)', 1, 1, 'L', 1, 'c6-L'),
    (REAL, 'theorem\\ exists_lt_of_sup\\ \\{s\\ :\\ Set\\ Real\\}\\ \\{L\\ ε\\ :\\ Real\\}\\ \\(hε\\ :\\ 0\\ <\\ ε\\)', 'theorem\\ exists_lt_of_sup\\ \\{s\\ :\\ Set\\ Real\\}\\ \\{L\\ ε\\ :\\ Real\\}\\ \\(hε\\ :\\ 0\\ <\\ ε\\)', 1, 1, 'ε', 1, 'c6-eps2'),
    (REAL, 'theorem\\ exists_lt_of_sup\\ \\{s\\ :\\ Set\\ Real\\}\\ \\{L\\ ε\\ :\\ Real\\}\\ \\(hε\\ :\\ 0\\ <\\ ε\\)', 'theorem\\ exists_lt_of_sup\\ \\{s\\ :\\ Set\\ Real\\}\\ \\{L\\ ε\\ :\\ Real\\}\\ \\(hε\\ :\\ 0\\ <\\ ε\\)', 1, 1, 'hε', 1, 'c6-heps2'),
    (REAL, '\\ \\ \\ \\ \\(hL\\ :\\ \\(∀\\ x\\ ∈\\ s,\\ x\\ ≤\\ L\\)\\ ∧\\ \\(∀\\ b,\\ \\(∀\\ x\\ ∈\\ s,\\ x\\ ≤\\ b\\)\\ →\\ L\\ ≤\\ b\\)\\)\\ :', '\\ \\ \\ \\ \\(hL\\ :\\ \\(∀\\ x\\ ∈\\ s,\\ x\\ ≤\\ L\\)\\ ∧\\ \\(∀\\ b,\\ \\(∀\\ x\\ ∈\\ s,\\ x\\ ≤\\ b\\)\\ →\\ L\\ ≤\\ b\\)\\)\\ :', 1, 1, 'hL', 1, 'c6-hL'),
    (REAL, '\\ \\ refine\\ by_contra\\ fun\\ hcon\\ =>\\ \\?_', '\\ \\ refine\\ by_contra\\ fun\\ hcon\\ =>\\ \\?_', 1, 1, 'hcon', 1, 'c6-hcon'),
    (REAL, '\\ \\ have\\ hub\\ :\\ ∀\\ x\\ ∈\\ s,\\ x\\ ≤\\ L\\ \\-\\ ε\\ :=\\ by', '\\ \\ have\\ hub\\ :\\ ∀\\ x\\ ∈\\ s,\\ x\\ ≤\\ L\\ \\-\\ ε\\ :=\\ by', 1, 1, 'hub', 1, 'c6-hub'),
    (REAL, '\\ \\ have\\ hcon2\\ :\\ L\\ ≤\\ L\\ \\-\\ ε\\ :=\\ hL\\.right\\ \\(L\\ \\-\\ ε\\)\\ hub', '\\ \\ have\\ hcon2\\ :\\ L\\ ≤\\ L\\ \\-\\ ε\\ :=\\ hL\\.right\\ \\(L\\ \\-\\ ε\\)\\ hub', 1, 1, 'hcon2', 1, 'c6-hcon2'),
    (REAL, '\\ \\ exact\\ \\(LinearOrderedField\\.sub_lt_self\\ hε\\)\\.right', '\\ \\ exact\\ \\(LinearOrderedField\\.sub_lt_self\\ hε\\)\\.right', 1, 1, 'sub_lt_self', 1, 'c6-sls'),
])

mblk('c_sqrt', [
    (REAL, ('/\\-\\-\\ `2\\ =\\ 1\\ \\+\\ 1`。\\ \\-/', '/\\-\\-\\ `2\\ =\\ 1\\ \\+\\ 1`。\\ \\-/', 1, 1), ('def\\ sqrtTwoSet\\ :\\ Set\\ Real\\ :=\\ fun\\ y\\ =>\\ 0\\ ≤\\ y\\ ∧\\ sq\\ y\\ <\\ 2', 'def\\ sqrtTwoSet\\ :\\ Set\\ Real\\ :=\\ fun\\ y\\ =>\\ 0\\ ≤\\ y\\ ∧\\ sq\\ y\\ <\\ 2', 1, 1)),
], [
    (REAL, 'theorem\\ two_eq\\ :\\ \\(2\\ :\\ Real\\)\\ =\\ 1\\ \\+\\ 1\\ :=\\ by', 'theorem\\ two_eq\\ :\\ \\(2\\ :\\ Real\\)\\ =\\ 1\\ \\+\\ 1\\ :=\\ by', 1, 1, 'Real', 1, 'c7-Real'),
    (REAL, 'theorem\\ two_pos\\ :\\ \\(0\\ :\\ Real\\)\\ <\\ 2\\ :=\\ by', 'theorem\\ two_pos\\ :\\ \\(0\\ :\\ Real\\)\\ <\\ 2\\ :=\\ by', 1, 1, 'Real', 1, 'c7-R2'),
    (REAL, 'theorem\\ mul_two\\ \\(a\\ :\\ Real\\)\\ :\\ a\\ \\*\\ 2\\ =\\ a\\ \\+\\ a\\ :=\\ by', 'theorem\\ mul_two\\ \\(a\\ :\\ Real\\)\\ :\\ a\\ \\*\\ 2\\ =\\ a\\ \\+\\ a\\ :=\\ by', 1, 1, 'a', 1, 'c7-a'),
    (REAL, 'theorem\\ two_lt_sq_of_le\\ \\{y\\ :\\ Real\\}\\ \\(h\\ :\\ \\(2\\ :\\ Real\\)\\ ≤\\ y\\)\\ :\\ \\(2\\ :\\ Real\\)\\ <\\ sq\\ y\\ :=\\ by', 'theorem\\ two_lt_sq_of_le\\ \\{y\\ :\\ Real\\}\\ \\(h\\ :\\ \\(2\\ :\\ Real\\)\\ ≤\\ y\\)\\ :\\ \\(2\\ :\\ Real\\)\\ <\\ sq\\ y\\ :=\\ by', 1, 1, 'y', 1, 'c7-y'),
    (REAL, 'theorem\\ two_lt_sq_of_le\\ \\{y\\ :\\ Real\\}\\ \\(h\\ :\\ \\(2\\ :\\ Real\\)\\ ≤\\ y\\)\\ :\\ \\(2\\ :\\ Real\\)\\ <\\ sq\\ y\\ :=\\ by', 'theorem\\ two_lt_sq_of_le\\ \\{y\\ :\\ Real\\}\\ \\(h\\ :\\ \\(2\\ :\\ Real\\)\\ ≤\\ y\\)\\ :\\ \\(2\\ :\\ Real\\)\\ <\\ sq\\ y\\ :=\\ by', 1, 1, 'h', 1, 'c7-h'),
    (REAL, 'def\\ sqrtTwoSet\\ :\\ Set\\ Real\\ :=\\ fun\\ y\\ =>\\ 0\\ ≤\\ y\\ ∧\\ sq\\ y\\ <\\ 2', 'def\\ sqrtTwoSet\\ :\\ Set\\ Real\\ :=\\ fun\\ y\\ =>\\ 0\\ ≤\\ y\\ ∧\\ sq\\ y\\ <\\ 2', 1, 1, 'sqrtTwoSet', 1, 'c7-set'),
])

mblk('c_sqrt2', [
    (REAL, ('/\\-\\-\\ \\*\\*√2\\ 的存在性\\*\\*：存在實數\\ `L`\\ 使\\ `L²\\ =\\ 2`（完備性第二次兌現）。\\ \\-/', '/\\-\\-\\ \\*\\*√2\\ 的存在性\\*\\*：存在實數\\ `L`\\ 使\\ `L²\\ =\\ 2`（完備性第二次兌現）。\\ \\-/', 1, 1), ('\\ \\ \\ \\ exact\\ le_antisymm\\ \\(sq\\ L\\)\\ 2\\ \\(le_of_not_lt\\ hnotgt\\)\\ \\(le_of_not_lt\\ hnotlt\\)', '\\ \\ \\ \\ exact\\ le_antisymm\\ \\(sq\\ L\\)\\ 2\\ \\(le_of_not_lt\\ hnotgt\\)\\ \\(le_of_not_lt\\ hnotlt\\)', 1, 1)),
], [
    (REAL, 'theorem\\ sqrt2_exists\\ :\\ ∃\\ L\\ :\\ Real,\\ sq\\ L\\ =\\ 2\\ :=\\ by', 'theorem\\ sqrt2_exists\\ :\\ ∃\\ L\\ :\\ Real,\\ sq\\ L\\ =\\ 2\\ :=\\ by', 1, 1, 'L', 1, 'c8-L'),
    (REAL, 'theorem\\ sqrt2_exists\\ :\\ ∃\\ L\\ :\\ Real,\\ sq\\ L\\ =\\ 2\\ :=\\ by', 'theorem\\ sqrt2_exists\\ :\\ ∃\\ L\\ :\\ Real,\\ sq\\ L\\ =\\ 2\\ :=\\ by', 1, 1, 'sq', 1, 'c8-sq'),
    (REAL, '\\ \\ have\\ h0S\\ :\\ \\(0\\ :\\ Real\\)\\ ∈\\ sqrtTwoSet\\ :=\\ by', '\\ \\ have\\ h0S\\ :\\ \\(0\\ :\\ Real\\)\\ ∈\\ sqrtTwoSet\\ :=\\ by', 1, 1, 'h0S', 1, 'c8-h0S'),
    (REAL, '\\ \\ \\ \\ show\\ 0\\ ≤\\ 0\\ ∧\\ sq\\ 0\\ <\\ 2', '\\ \\ \\ \\ show\\ 0\\ ≤\\ 0\\ ∧\\ sq\\ 0\\ <\\ 2', 1, 1, 'sq', 1, 'c8-sq2'),
    (REAL, '\\ \\ have\\ hSne\\ :\\ ∃\\ x,\\ x\\ ∈\\ sqrtTwoSet\\ :=\\ ⟨0,\\ h0S⟩', '\\ \\ have\\ hSne\\ :\\ ∃\\ x,\\ x\\ ∈\\ sqrtTwoSet\\ :=\\ ⟨0,\\ h0S⟩', 1, 1, 'hSne', 1, 'c8-hSne'),
    (REAL, '\\ \\ have\\ hSbd\\ :\\ ∃\\ b,\\ ∀\\ y\\ ∈\\ sqrtTwoSet,\\ y\\ ≤\\ b\\ :=\\ by', '\\ \\ have\\ hSbd\\ :\\ ∃\\ b,\\ ∀\\ y\\ ∈\\ sqrtTwoSet,\\ y\\ ≤\\ b\\ :=\\ by', 1, 1, 'hSbd', 1, 'c8-hSbd'),
    (REAL, "\\ \\ \\ \\ have\\ hy'\\ :\\ 0\\ ≤\\ y\\ ∧\\ sq\\ y\\ <\\ 2\\ :=\\ hy", '\\ \\ \\ \\ intro\\ y\\ hy', -1, 1, 'y', 1, 'c8-y'),
    (REAL, "\\ \\ \\ \\ have\\ hy'\\ :\\ 0\\ ≤\\ y\\ ∧\\ sq\\ y\\ <\\ 2\\ :=\\ hy", '\\ \\ \\ \\ intro\\ y\\ hy', -1, 1, 'hy', 1, 'c8-hy'),
    (REAL, '\\ \\ cases\\ completeness\\ sqrtTwoSet\\ hSne\\ hSbd\\ with', '\\ \\ cases\\ completeness\\ sqrtTwoSet\\ hSne\\ hSbd\\ with', 1, 1, 'completeness', 1, 'c8-comp'),
    (REAL, '\\ \\ cases\\ completeness\\ sqrtTwoSet\\ hSne\\ hSbd\\ with', '\\ \\ cases\\ completeness\\ sqrtTwoSet\\ hSne\\ hSbd\\ with', 1, 1, 'sqrtTwoSet', 1, 'c8-set'),
    (REAL, '\\ \\ \\ \\ have\\ hL0\\ :\\ \\(0\\ :\\ Real\\)\\ ≤\\ L\\ :=\\ hL\\.left\\ 0\\ h0S', '\\ \\ \\|\\ intro\\ L\\ hL\\ =>', -1, 1, 'L', 1, 'c8-L2'),
    (REAL, '\\ \\ \\ \\ have\\ hL0\\ :\\ \\(0\\ :\\ Real\\)\\ ≤\\ L\\ :=\\ hL\\.left\\ 0\\ h0S', '\\ \\ \\|\\ intro\\ L\\ hL\\ =>', -1, 1, 'hL', 1, 'c8-hL'),
])

mblk('c_abs', [
    (ORDER, ('/\\-\\-\\ 絕對值（以\\ `ite`\\ 定義，非可計算）。\\ \\-/', '/\\-\\-\\ 絕對值（以\\ `ite`\\ 定義，非可計算）。\\ \\-/', 1, 1), ('/\\-\\-\\ 三角不等式。\\ \\-/', '\\ \\ \\ \\ \\ \\ rwa\\ \\[Ring\\.neg_neg\\]\\ at\\ hh', -1, 1)),
], [
    (ORDER, 'noncomputable\\ def\\ abs\\ \\(x\\ :\\ F\\)\\ :\\ F\\ :=\\ if\\ 0\\ ≤\\ x\\ then\\ x\\ else\\ \\-x', 'noncomputable\\ def\\ abs\\ \\(x\\ :\\ F\\)\\ :\\ F\\ :=\\ if\\ 0\\ ≤\\ x\\ then\\ x\\ else\\ \\-x', 1, 1, 'abs', 1, 'c9-abs'),
    (ORDER, 'noncomputable\\ def\\ abs\\ \\(x\\ :\\ F\\)\\ :\\ F\\ :=\\ if\\ 0\\ ≤\\ x\\ then\\ x\\ else\\ \\-x', 'noncomputable\\ def\\ abs\\ \\(x\\ :\\ F\\)\\ :\\ F\\ :=\\ if\\ 0\\ ≤\\ x\\ then\\ x\\ else\\ \\-x', 1, 1, 'x', 1, 'c9-x'),
    (ORDER, 'noncomputable\\ def\\ abs\\ \\(x\\ :\\ F\\)\\ :\\ F\\ :=\\ if\\ 0\\ ≤\\ x\\ then\\ x\\ else\\ \\-x', 'noncomputable\\ def\\ abs\\ \\(x\\ :\\ F\\)\\ :\\ F\\ :=\\ if\\ 0\\ ≤\\ x\\ then\\ x\\ else\\ \\-x', 1, 1, 'F', 1, 'c9-F'),
    (ORDER, 'theorem\\ abs_of_nonneg\\ \\{x\\ :\\ F\\}\\ \\(h\\ :\\ 0\\ ≤\\ x\\)\\ :\\ abs\\ x\\ =\\ x\\ :=\\ by', 'theorem\\ abs_of_nonneg\\ \\{x\\ :\\ F\\}\\ \\(h\\ :\\ 0\\ ≤\\ x\\)\\ :\\ abs\\ x\\ =\\ x\\ :=\\ by', 1, 1, 'x', 1, 'c9-onx'),
    (ORDER, 'theorem\\ abs_of_nonneg\\ \\{x\\ :\\ F\\}\\ \\(h\\ :\\ 0\\ ≤\\ x\\)\\ :\\ abs\\ x\\ =\\ x\\ :=\\ by', 'theorem\\ abs_of_nonneg\\ \\{x\\ :\\ F\\}\\ \\(h\\ :\\ 0\\ ≤\\ x\\)\\ :\\ abs\\ x\\ =\\ x\\ :=\\ by', 1, 1, 'h', 1, 'c9-onh'),
    (ORDER, 'theorem\\ abs_of_nonpos\\ \\{x\\ :\\ F\\}\\ \\(h\\ :\\ x\\ ≤\\ 0\\)\\ :\\ abs\\ x\\ =\\ \\-x\\ :=\\ by', 'theorem\\ abs_of_nonpos\\ \\{x\\ :\\ F\\}\\ \\(h\\ :\\ x\\ ≤\\ 0\\)\\ :\\ abs\\ x\\ =\\ \\-x\\ :=\\ by', 1, 1, 'x', 1, 'c9-opx'),
    (ORDER, 'theorem\\ abs_of_nonpos\\ \\{x\\ :\\ F\\}\\ \\(h\\ :\\ x\\ ≤\\ 0\\)\\ :\\ abs\\ x\\ =\\ \\-x\\ :=\\ by', 'theorem\\ abs_of_nonpos\\ \\{x\\ :\\ F\\}\\ \\(h\\ :\\ x\\ ≤\\ 0\\)\\ :\\ abs\\ x\\ =\\ \\-x\\ :=\\ by', 1, 1, 'h', 1, 'c9-oph'),
    (ORDER, 'theorem\\ abs_neg\\ \\(x\\ :\\ F\\)\\ :\\ abs\\ \\(\\-x\\)\\ =\\ abs\\ x\\ :=\\ by', 'theorem\\ abs_neg\\ \\(x\\ :\\ F\\)\\ :\\ abs\\ \\(\\-x\\)\\ =\\ abs\\ x\\ :=\\ by', 1, 1, 'x', 1, 'c9-anx'),
    (ORDER, 'theorem\\ abs_nonneg\\ \\(x\\ :\\ F\\)\\ :\\ 0\\ ≤\\ abs\\ x\\ :=\\ by', 'theorem\\ abs_nonneg\\ \\(x\\ :\\ F\\)\\ :\\ 0\\ ≤\\ abs\\ x\\ :=\\ by', 1, 1, 'x', 1, 'c9-nnx'),
    (ORDER, 'theorem\\ le_abs_self\\ \\(x\\ :\\ F\\)\\ :\\ x\\ ≤\\ abs\\ x\\ :=\\ by', 'theorem\\ le_abs_self\\ \\(x\\ :\\ F\\)\\ :\\ x\\ ≤\\ abs\\ x\\ :=\\ by', 1, 1, 'x', 1, 'c9-lax'),
    (ORDER, 'theorem\\ neg_le_abs_self\\ \\(x\\ :\\ F\\)\\ :\\ \\-x\\ ≤\\ abs\\ x\\ :=\\ by', 'theorem\\ neg_le_abs_self\\ \\(x\\ :\\ F\\)\\ :\\ \\-x\\ ≤\\ abs\\ x\\ :=\\ by', 1, 1, 'x', 1, 'c9-nlx'),
    (ORDER, 'theorem\\ abs_le\\ \\{x\\ y\\ :\\ F\\}\\ :\\ abs\\ x\\ ≤\\ y\\ ↔\\ \\-y\\ ≤\\ x\\ ∧\\ x\\ ≤\\ y\\ :=\\ by', 'theorem\\ abs_le\\ \\{x\\ y\\ :\\ F\\}\\ :\\ abs\\ x\\ ≤\\ y\\ ↔\\ \\-y\\ ≤\\ x\\ ∧\\ x\\ ≤\\ y\\ :=\\ by', 1, 1, 'x', 1, 'c9-alx'),
    (ORDER, 'theorem\\ abs_le\\ \\{x\\ y\\ :\\ F\\}\\ :\\ abs\\ x\\ ≤\\ y\\ ↔\\ \\-y\\ ≤\\ x\\ ∧\\ x\\ ≤\\ y\\ :=\\ by', 'theorem\\ abs_le\\ \\{x\\ y\\ :\\ F\\}\\ :\\ abs\\ x\\ ≤\\ y\\ ↔\\ \\-y\\ ≤\\ x\\ ∧\\ x\\ ≤\\ y\\ :=\\ by', 1, 1, 'y', 1, 'c9-aly'),
])

mblk('c_tri', [
    (ORDER, ('theorem\\ abs_triangle\\ \\(a\\ b\\ :\\ F\\)\\ :\\ abs\\ \\(a\\ \\+\\ b\\)\\ ≤\\ abs\\ a\\ \\+\\ abs\\ b\\ :=\\ by', 'theorem\\ abs_triangle\\ \\(a\\ b\\ :\\ F\\)\\ :\\ abs\\ \\(a\\ \\+\\ b\\)\\ ≤\\ abs\\ a\\ \\+\\ abs\\ b\\ :=\\ by', 1, 1), ('/\\-\\-\\ 非正乘非負為非正。\\ \\-/', '/\\-\\-\\ 非正乘非負為非正。\\ \\-/', 1, 1)),
], [
    (ORDER, 'theorem\\ abs_triangle\\ \\(a\\ b\\ :\\ F\\)\\ :\\ abs\\ \\(a\\ \\+\\ b\\)\\ ≤\\ abs\\ a\\ \\+\\ abs\\ b\\ :=\\ by', 'theorem\\ abs_triangle\\ \\(a\\ b\\ :\\ F\\)\\ :\\ abs\\ \\(a\\ \\+\\ b\\)\\ ≤\\ abs\\ a\\ \\+\\ abs\\ b\\ :=\\ by', 1, 1, 'a', 1, 'c10-a'),
    (ORDER, 'theorem\\ abs_triangle\\ \\(a\\ b\\ :\\ F\\)\\ :\\ abs\\ \\(a\\ \\+\\ b\\)\\ ≤\\ abs\\ a\\ \\+\\ abs\\ b\\ :=\\ by', 'theorem\\ abs_triangle\\ \\(a\\ b\\ :\\ F\\)\\ :\\ abs\\ \\(a\\ \\+\\ b\\)\\ ≤\\ abs\\ a\\ \\+\\ abs\\ b\\ :=\\ by', 1, 1, 'b', 1, 'c10-b'),
    (ORDER, 'theorem\\ abs_triangle\\ \\(a\\ b\\ :\\ F\\)\\ :\\ abs\\ \\(a\\ \\+\\ b\\)\\ ≤\\ abs\\ a\\ \\+\\ abs\\ b\\ :=\\ by', 'theorem\\ abs_triangle\\ \\(a\\ b\\ :\\ F\\)\\ :\\ abs\\ \\(a\\ \\+\\ b\\)\\ ≤\\ abs\\ a\\ \\+\\ abs\\ b\\ :=\\ by', 1, 1, 'F', 1, 'c10-F'),
])

mblk('c_mm', [
    (ORDER, ('/\\-\\-\\ 兩數的較小者。\\ \\-/', '/\\-\\-\\ 兩數的較小者。\\ \\-/', 1, 1), ('\\ \\ exact\\ hmul', '\\ \\ exact\\ hmul', 1, 1)),
], [
    (ORDER, 'noncomputable\\ def\\ min\\ \\(a\\ b\\ :\\ F\\)\\ :\\ F\\ :=\\ if\\ a\\ ≤\\ b\\ then\\ a\\ else\\ b', 'noncomputable\\ def\\ min\\ \\(a\\ b\\ :\\ F\\)\\ :\\ F\\ :=\\ if\\ a\\ ≤\\ b\\ then\\ a\\ else\\ b', 1, 1, 'min', 1, 'c11-min'),
    (ORDER, 'noncomputable\\ def\\ min\\ \\(a\\ b\\ :\\ F\\)\\ :\\ F\\ :=\\ if\\ a\\ ≤\\ b\\ then\\ a\\ else\\ b', 'noncomputable\\ def\\ min\\ \\(a\\ b\\ :\\ F\\)\\ :\\ F\\ :=\\ if\\ a\\ ≤\\ b\\ then\\ a\\ else\\ b', 1, 1, 'a', 1, 'c11-a'),
    (ORDER, 'noncomputable\\ def\\ min\\ \\(a\\ b\\ :\\ F\\)\\ :\\ F\\ :=\\ if\\ a\\ ≤\\ b\\ then\\ a\\ else\\ b', 'noncomputable\\ def\\ min\\ \\(a\\ b\\ :\\ F\\)\\ :\\ F\\ :=\\ if\\ a\\ ≤\\ b\\ then\\ a\\ else\\ b', 1, 1, 'b', 1, 'c11-b'),
    (ORDER, 'noncomputable\\ def\\ min\\ \\(a\\ b\\ :\\ F\\)\\ :\\ F\\ :=\\ if\\ a\\ ≤\\ b\\ then\\ a\\ else\\ b', 'noncomputable\\ def\\ min\\ \\(a\\ b\\ :\\ F\\)\\ :\\ F\\ :=\\ if\\ a\\ ≤\\ b\\ then\\ a\\ else\\ b', 1, 1, 'F', 1, 'c11-F'),
    (ORDER, 'theorem\\ min_le_left\\ \\(a\\ b\\ :\\ F\\)\\ :\\ min\\ a\\ b\\ ≤\\ a\\ :=\\ by', 'theorem\\ min_le_left\\ \\(a\\ b\\ :\\ F\\)\\ :\\ min\\ a\\ b\\ ≤\\ a\\ :=\\ by', 1, 1, 'a', 1, 'c11-mla'),
    (ORDER, 'theorem\\ min_le_left\\ \\(a\\ b\\ :\\ F\\)\\ :\\ min\\ a\\ b\\ ≤\\ a\\ :=\\ by', 'theorem\\ min_le_left\\ \\(a\\ b\\ :\\ F\\)\\ :\\ min\\ a\\ b\\ ≤\\ a\\ :=\\ by', 1, 1, 'b', 1, 'c11-mlb'),
    (ORDER, 'theorem\\ min_le_right\\ \\(a\\ b\\ :\\ F\\)\\ :\\ min\\ a\\ b\\ ≤\\ b\\ :=\\ by', 'theorem\\ min_le_right\\ \\(a\\ b\\ :\\ F\\)\\ :\\ min\\ a\\ b\\ ≤\\ b\\ :=\\ by', 1, 1, 'a', 1, 'c11-mra'),
    (ORDER, 'theorem\\ min_le_right\\ \\(a\\ b\\ :\\ F\\)\\ :\\ min\\ a\\ b\\ ≤\\ b\\ :=\\ by', 'theorem\\ min_le_right\\ \\(a\\ b\\ :\\ F\\)\\ :\\ min\\ a\\ b\\ ≤\\ b\\ :=\\ by', 1, 1, 'b', 1, 'c11-mrb'),
    (ORDER, 'theorem\\ lt_min\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(hb\\ :\\ a\\ <\\ b\\)\\ \\(hc\\ :\\ a\\ <\\ c\\)\\ :\\ a\\ <\\ min\\ b\\ c\\ :=\\ by', 'theorem\\ lt_min\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(hb\\ :\\ a\\ <\\ b\\)\\ \\(hc\\ :\\ a\\ <\\ c\\)\\ :\\ a\\ <\\ min\\ b\\ c\\ :=\\ by', 1, 1, 'a', 1, 'c11-lta'),
    (ORDER, 'theorem\\ lt_min\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(hb\\ :\\ a\\ <\\ b\\)\\ \\(hc\\ :\\ a\\ <\\ c\\)\\ :\\ a\\ <\\ min\\ b\\ c\\ :=\\ by', 'theorem\\ lt_min\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(hb\\ :\\ a\\ <\\ b\\)\\ \\(hc\\ :\\ a\\ <\\ c\\)\\ :\\ a\\ <\\ min\\ b\\ c\\ :=\\ by', 1, 1, 'b', 1, 'c11-ltb'),
    (ORDER, 'theorem\\ lt_min\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(hb\\ :\\ a\\ <\\ b\\)\\ \\(hc\\ :\\ a\\ <\\ c\\)\\ :\\ a\\ <\\ min\\ b\\ c\\ :=\\ by', 'theorem\\ lt_min\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(hb\\ :\\ a\\ <\\ b\\)\\ \\(hc\\ :\\ a\\ <\\ c\\)\\ :\\ a\\ <\\ min\\ b\\ c\\ :=\\ by', 1, 1, 'c', 1, 'c11-ltc'),
    (ORDER, 'theorem\\ lt_min\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(hb\\ :\\ a\\ <\\ b\\)\\ \\(hc\\ :\\ a\\ <\\ c\\)\\ :\\ a\\ <\\ min\\ b\\ c\\ :=\\ by', 'theorem\\ lt_min\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(hb\\ :\\ a\\ <\\ b\\)\\ \\(hc\\ :\\ a\\ <\\ c\\)\\ :\\ a\\ <\\ min\\ b\\ c\\ :=\\ by', 1, 1, 'hb', 1, 'c11-lthb'),
    (ORDER, 'theorem\\ lt_min\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(hb\\ :\\ a\\ <\\ b\\)\\ \\(hc\\ :\\ a\\ <\\ c\\)\\ :\\ a\\ <\\ min\\ b\\ c\\ :=\\ by', 'theorem\\ lt_min\\ \\{a\\ b\\ c\\ :\\ F\\}\\ \\(hb\\ :\\ a\\ <\\ b\\)\\ \\(hc\\ :\\ a\\ <\\ c\\)\\ :\\ a\\ <\\ min\\ b\\ c\\ :=\\ by', 1, 1, 'hc', 1, 'c11-lthc'),
    (ORDER, 'noncomputable\\ def\\ max\\ \\(a\\ b\\ :\\ F\\)\\ :\\ F\\ :=\\ if\\ a\\ ≤\\ b\\ then\\ b\\ else\\ a', 'noncomputable\\ def\\ max\\ \\(a\\ b\\ :\\ F\\)\\ :\\ F\\ :=\\ if\\ a\\ ≤\\ b\\ then\\ b\\ else\\ a', 1, 1, 'max', 1, 'c11-max'),
    (ORDER, 'theorem\\ le_max_left\\ \\(a\\ b\\ :\\ F\\)\\ :\\ a\\ ≤\\ max\\ a\\ b\\ :=\\ by', 'theorem\\ le_max_left\\ \\(a\\ b\\ :\\ F\\)\\ :\\ a\\ ≤\\ max\\ a\\ b\\ :=\\ by', 1, 1, 'a', 1, 'c11-mxa'),
    (ORDER, 'theorem\\ le_max_left\\ \\(a\\ b\\ :\\ F\\)\\ :\\ a\\ ≤\\ max\\ a\\ b\\ :=\\ by', 'theorem\\ le_max_left\\ \\(a\\ b\\ :\\ F\\)\\ :\\ a\\ ≤\\ max\\ a\\ b\\ :=\\ by', 1, 1, 'b', 1, 'c11-mxb'),
    (ORDER, 'noncomputable\\ def\\ half\\ \\(ε\\ :\\ F\\)\\ :\\ F\\ :=\\ ε\\ \\*\\ inv\\ \\(1\\ \\+\\ 1\\)', 'noncomputable\\ def\\ half\\ \\(ε\\ :\\ F\\)\\ :\\ F\\ :=\\ ε\\ \\*\\ inv\\ \\(1\\ \\+\\ 1\\)', 1, 1, 'half', 1, 'c11-half'),
    (ORDER, 'noncomputable\\ def\\ half\\ \\(ε\\ :\\ F\\)\\ :\\ F\\ :=\\ ε\\ \\*\\ inv\\ \\(1\\ \\+\\ 1\\)', 'noncomputable\\ def\\ half\\ \\(ε\\ :\\ F\\)\\ :\\ F\\ :=\\ ε\\ \\*\\ inv\\ \\(1\\ \\+\\ 1\\)', 1, 1, 'ε', 1, 'c11-heps'),
    (ORDER, 'theorem\\ half_pos\\ \\{ε\\ :\\ F\\}\\ \\(h\\ :\\ 0\\ <\\ ε\\)\\ :\\ 0\\ <\\ half\\ ε\\ :=\\ by', 'theorem\\ half_pos\\ \\{ε\\ :\\ F\\}\\ \\(h\\ :\\ 0\\ <\\ ε\\)\\ :\\ 0\\ <\\ half\\ ε\\ :=\\ by', 1, 1, 'ε', 1, 'c11-hpeps'),
    (ORDER, 'theorem\\ half_pos\\ \\{ε\\ :\\ F\\}\\ \\(h\\ :\\ 0\\ <\\ ε\\)\\ :\\ 0\\ <\\ half\\ ε\\ :=\\ by', 'theorem\\ half_pos\\ \\{ε\\ :\\ F\\}\\ \\(h\\ :\\ 0\\ <\\ ε\\)\\ :\\ 0\\ <\\ half\\ ε\\ :=\\ by', 1, 1, 'h', 1, 'c11-hph'),
    (ORDER, 'theorem\\ half_add\\ \\(ε\\ :\\ F\\)\\ :\\ half\\ ε\\ \\+\\ half\\ ε\\ =\\ ε\\ :=\\ by', 'theorem\\ half_add\\ \\(ε\\ :\\ F\\)\\ :\\ half\\ ε\\ \\+\\ half\\ ε\\ =\\ ε\\ :=\\ by', 1, 1, 'ε', 1, 'c11-haeps'),
    (ORDER, 'theorem\\ half_lt_self\\ \\{ε\\ :\\ F\\}\\ \\(h\\ :\\ 0\\ <\\ ε\\)\\ :\\ half\\ ε\\ <\\ ε\\ :=\\ by', 'theorem\\ half_lt_self\\ \\{ε\\ :\\ F\\}\\ \\(h\\ :\\ 0\\ <\\ ε\\)\\ :\\ half\\ ε\\ <\\ ε\\ :=\\ by', 1, 1, 'ε', 1, 'c11-hseps'),
    (ORDER, 'theorem\\ half_lt_self\\ \\{ε\\ :\\ F\\}\\ \\(h\\ :\\ 0\\ <\\ ε\\)\\ :\\ half\\ ε\\ <\\ ε\\ :=\\ by', 'theorem\\ half_lt_self\\ \\{ε\\ :\\ F\\}\\ \\(h\\ :\\ 0\\ <\\ ε\\)\\ :\\ half\\ ε\\ <\\ ε\\ :=\\ by', 1, 1, 'h', 1, 'c11-hsh'),
])

mblk('c_lim', [
    (LIMITS, ('/\\-\\-\\ ε\\-δ\\ 極限：`f\\ x\\ →\\ L`\\ 當\\ `x\\ →\\ a`。\\ \\-/', '/\\-\\-\\ ε\\-δ\\ 極限：`f\\ x\\ →\\ L`\\ 當\\ `x\\ →\\ a`。\\ \\-/', 1, 1), ('/\\-\\-\\ 極限對加法封閉（ε/2\\ 與\\ `min`）。\\ \\-/', '\\ \\ exact\\ hε', -1, 1)),
], [
    (LIMITS, 'def\\ TendsTo\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ \\(L\\ :\\ F\\)\\ :\\ Prop\\ :=', 'def\\ TendsTo\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ \\(L\\ :\\ F\\)\\ :\\ Prop\\ :=', 1, 1, 'TendsTo', 1, 'c12-TendsTo'),
    (LIMITS, 'def\\ TendsTo\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ \\(L\\ :\\ F\\)\\ :\\ Prop\\ :=', 'def\\ TendsTo\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ \\(L\\ :\\ F\\)\\ :\\ Prop\\ :=', 1, 1, 'f', 1, 'c12-f'),
    (LIMITS, 'def\\ TendsTo\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ \\(L\\ :\\ F\\)\\ :\\ Prop\\ :=', 'def\\ TendsTo\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ \\(L\\ :\\ F\\)\\ :\\ Prop\\ :=', 1, 1, 'a', 1, 'c12-a'),
    (LIMITS, 'def\\ TendsTo\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ \\(L\\ :\\ F\\)\\ :\\ Prop\\ :=', 'def\\ TendsTo\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ \\(L\\ :\\ F\\)\\ :\\ Prop\\ :=', 1, 1, 'L', 1, 'c12-L'),
    (LIMITS, 'def\\ TendsTo\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ \\(L\\ :\\ F\\)\\ :\\ Prop\\ :=', 'def\\ TendsTo\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ \\(L\\ :\\ F\\)\\ :\\ Prop\\ :=', 1, 1, 'F', 1, 'c12-F'),
    (LIMITS, 'theorem\\ lim_const\\ \\(c\\ :\\ F\\)\\ \\(a\\ :\\ X\\)\\ :\\ TendsTo\\ \\(fun\\ _\\ :\\ X\\ =>\\ c\\)\\ a\\ c\\ :=\\ by', 'theorem\\ lim_const\\ \\(c\\ :\\ F\\)\\ \\(a\\ :\\ X\\)\\ :\\ TendsTo\\ \\(fun\\ _\\ :\\ X\\ =>\\ c\\)\\ a\\ c\\ :=\\ by', 1, 1, 'c', 1, 'c12-c'),
    (LIMITS, 'theorem\\ lim_const\\ \\(c\\ :\\ F\\)\\ \\(a\\ :\\ X\\)\\ :\\ TendsTo\\ \\(fun\\ _\\ :\\ X\\ =>\\ c\\)\\ a\\ c\\ :=\\ by', 'theorem\\ lim_const\\ \\(c\\ :\\ F\\)\\ \\(a\\ :\\ X\\)\\ :\\ TendsTo\\ \\(fun\\ _\\ :\\ X\\ =>\\ c\\)\\ a\\ c\\ :=\\ by', 1, 1, 'a', 1, 'c12-ca'),
    (LIMITS, '\\ \\ refine\\ ⟨1,\\ zero_lt_one,\\ \\?_⟩', '\\ \\ intro\\ ε\\ hε', -1, 1, 'ε', 1, 'c12-eps'),
    (LIMITS, '\\ \\ refine\\ ⟨1,\\ zero_lt_one,\\ \\?_⟩', '\\ \\ intro\\ ε\\ hε', -1, 1, 'hε', 1, 'c12-heps'),
    (LIMITS, '\\ \\ intro\\ x\\ _\\ _', '\\ \\ intro\\ x\\ _\\ _', 1, 1, 'x', 1, 'c12-x'),
    (LIMITS, '/\\-\\-\\ 極限對加法封閉（ε/2\\ 與\\ `min`）。\\ \\-/', '\\ \\ exact\\ hε', -1, 1, 'hε', 1, 'c12-heps2'),
    (LIMITS, 'def\\ TendsTo\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ \\(L\\ :\\ F\\)\\ :\\ Prop\\ :=', 'def\\ TendsTo\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ \\(L\\ :\\ F\\)\\ :\\ Prop\\ :=', 1, 1, 'X', 1, 'c12-X'),
])

mblk('c_limadd', [
    (LIMITS, ('theorem\\ lim_add\\ \\{f\\ g\\ :\\ X\\ →\\ F\\}\\ \\{a\\ :\\ X\\}\\ \\{L\\ M\\ :\\ F\\}', 'theorem\\ lim_add\\ \\{f\\ g\\ :\\ X\\ →\\ F\\}\\ \\{a\\ :\\ X\\}\\ \\{L\\ M\\ :\\ F\\}', 1, 1), ('/\\-\\-\\ 極限對取負封閉。\\ \\-/', '\\ \\ \\ \\ \\ \\ exact\\ lt_of_le_of_lt\\ htri\\ hsum', -1, 1)),
], [
    (LIMITS, 'theorem\\ lim_add\\ \\{f\\ g\\ :\\ X\\ →\\ F\\}\\ \\{a\\ :\\ X\\}\\ \\{L\\ M\\ :\\ F\\}', 'theorem\\ lim_add\\ \\{f\\ g\\ :\\ X\\ →\\ F\\}\\ \\{a\\ :\\ X\\}\\ \\{L\\ M\\ :\\ F\\}', 1, 1, 'f', 1, 'c13-f'),
    (LIMITS, 'theorem\\ lim_add\\ \\{f\\ g\\ :\\ X\\ →\\ F\\}\\ \\{a\\ :\\ X\\}\\ \\{L\\ M\\ :\\ F\\}', 'theorem\\ lim_add\\ \\{f\\ g\\ :\\ X\\ →\\ F\\}\\ \\{a\\ :\\ X\\}\\ \\{L\\ M\\ :\\ F\\}', 1, 1, 'X', 1, 'c13-X'),
    (LIMITS, 'theorem\\ lim_add\\ \\{f\\ g\\ :\\ X\\ →\\ F\\}\\ \\{a\\ :\\ X\\}\\ \\{L\\ M\\ :\\ F\\}', 'theorem\\ lim_add\\ \\{f\\ g\\ :\\ X\\ →\\ F\\}\\ \\{a\\ :\\ X\\}\\ \\{L\\ M\\ :\\ F\\}', 1, 1, 'g', 1, 'c13-g'),
    (LIMITS, 'theorem\\ lim_add\\ \\{f\\ g\\ :\\ X\\ →\\ F\\}\\ \\{a\\ :\\ X\\}\\ \\{L\\ M\\ :\\ F\\}', 'theorem\\ lim_add\\ \\{f\\ g\\ :\\ X\\ →\\ F\\}\\ \\{a\\ :\\ X\\}\\ \\{L\\ M\\ :\\ F\\}', 1, 1, 'a', 1, 'c13-a'),
    (LIMITS, 'theorem\\ lim_add\\ \\{f\\ g\\ :\\ X\\ →\\ F\\}\\ \\{a\\ :\\ X\\}\\ \\{L\\ M\\ :\\ F\\}', 'theorem\\ lim_add\\ \\{f\\ g\\ :\\ X\\ →\\ F\\}\\ \\{a\\ :\\ X\\}\\ \\{L\\ M\\ :\\ F\\}', 1, 1, 'L', 1, 'c13-L'),
    (LIMITS, 'theorem\\ lim_add\\ \\{f\\ g\\ :\\ X\\ →\\ F\\}\\ \\{a\\ :\\ X\\}\\ \\{L\\ M\\ :\\ F\\}', 'theorem\\ lim_add\\ \\{f\\ g\\ :\\ X\\ →\\ F\\}\\ \\{a\\ :\\ X\\}\\ \\{L\\ M\\ :\\ F\\}', 1, 1, 'M', 1, 'c13-M'),
    (LIMITS, '\\ \\ \\ \\ TendsTo\\ \\(fun\\ x\\ =>\\ f\\ x\\ \\+\\ g\\ x\\)\\ a\\ \\(L\\ \\+\\ M\\)\\ :=\\ by', '\\ \\ \\ \\ \\(hf\\ :\\ TendsTo\\ f\\ a\\ L\\)\\ \\(hg\\ :\\ TendsTo\\ g\\ a\\ M\\)\\ :', -1, 1, 'hf', 1, 'c13-hf'),
    (LIMITS, '\\ \\ \\ \\ TendsTo\\ \\(fun\\ x\\ =>\\ f\\ x\\ \\+\\ g\\ x\\)\\ a\\ \\(L\\ \\+\\ M\\)\\ :=\\ by', '\\ \\ \\ \\ \\(hf\\ :\\ TendsTo\\ f\\ a\\ L\\)\\ \\(hg\\ :\\ TendsTo\\ g\\ a\\ M\\)\\ :', -1, 1, 'hg', 1, 'c13-hg'),
    (LIMITS, '\\ \\ have\\ hh\\ :\\ 0\\ <\\ half\\ ε\\ :=\\ half_pos\\ hε', '\\ \\ have\\ hh\\ :\\ 0\\ <\\ half\\ ε\\ :=\\ half_pos\\ hε', 1, 1, 'hh', 1, 'c13-hh'),
    (LIMITS, '\\ \\ \\ \\ cases\\ hg\\ \\(half\\ ε\\)\\ hh\\ with', '\\ \\ \\|\\ intro\\ δ1\\ h1\\ =>', -1, 1, 'δ1', 1, 'c13-d1'),
    (LIMITS, '\\ \\ \\ \\ cases\\ hg\\ \\(half\\ ε\\)\\ hh\\ with', '\\ \\ \\|\\ intro\\ δ1\\ h1\\ =>', -1, 1, 'h1', 1, 'c13-h1'),
    (LIMITS, '\\ \\ \\ \\ \\ \\ refine\\ ⟨min\\ δ1\\ δ2,\\ lt_min\\ h1\\.left\\ h2\\.left,\\ \\?_⟩', '\\ \\ \\ \\ \\|\\ intro\\ δ2\\ h2\\ =>', -1, 1, 'δ2', 1, 'c13-d2'),
    (LIMITS, '\\ \\ \\ \\ \\ \\ refine\\ ⟨min\\ δ1\\ δ2,\\ lt_min\\ h1\\.left\\ h2\\.left,\\ \\?_⟩', '\\ \\ \\ \\ \\|\\ intro\\ δ2\\ h2\\ =>', -1, 1, 'h2', 1, 'c13-h2'),
    (LIMITS, '\\ \\ \\ \\ \\ \\ have\\ hd1\\ :\\ dist\\ x\\ a\\ <\\ δ1\\ :=\\ lt_of_lt_of_le\\ hd\\ \\(min_le_left\\ δ1\\ δ2\\)', '\\ \\ \\ \\ \\ \\ intro\\ x\\ hx\\ hd', -1, 1, 'x', 1, 'c13-x'),
    (LIMITS, '\\ \\ \\ \\ \\ \\ have\\ hd1\\ :\\ dist\\ x\\ a\\ <\\ δ1\\ :=\\ lt_of_lt_of_le\\ hd\\ \\(min_le_left\\ δ1\\ δ2\\)', '\\ \\ \\ \\ \\ \\ intro\\ x\\ hx\\ hd', -1, 1, 'hx', 1, 'c13-hx'),
    (LIMITS, '\\ \\ \\ \\ \\ \\ have\\ hd1\\ :\\ dist\\ x\\ a\\ <\\ δ1\\ :=\\ lt_of_lt_of_le\\ hd\\ \\(min_le_left\\ δ1\\ δ2\\)', '\\ \\ \\ \\ \\ \\ intro\\ x\\ hx\\ hd', -1, 1, 'hd', 1, 'c13-hd'),
    (LIMITS, '\\ \\ \\ \\ \\ \\ have\\ hd1\\ :\\ dist\\ x\\ a\\ <\\ δ1\\ :=\\ lt_of_lt_of_le\\ hd\\ \\(min_le_left\\ δ1\\ δ2\\)', '\\ \\ \\ \\ \\ \\ have\\ hd1\\ :\\ dist\\ x\\ a\\ <\\ δ1\\ :=\\ lt_of_lt_of_le\\ hd\\ \\(min_le_left\\ δ1\\ δ2\\)', 1, 1, 'hd1', 1, 'c13-hd1'),
    (LIMITS, '\\ \\ \\ \\ \\ \\ have\\ hd2\\ :\\ dist\\ x\\ a\\ <\\ δ2\\ :=\\ lt_of_lt_of_le\\ hd\\ \\(min_le_right\\ δ1\\ δ2\\)', '\\ \\ \\ \\ \\ \\ have\\ hd2\\ :\\ dist\\ x\\ a\\ <\\ δ2\\ :=\\ lt_of_lt_of_le\\ hd\\ \\(min_le_right\\ δ1\\ δ2\\)', 1, 1, 'hd2', 1, 'c13-hd2'),
    (LIMITS, '\\ \\ \\ \\ \\ \\ have\\ hfε\\ :\\ abs\\ \\(f\\ x\\ \\-\\ L\\)\\ <\\ half\\ ε\\ :=\\ h1\\.right\\ x\\ hx\\ hd1', '\\ \\ \\ \\ \\ \\ have\\ hfε\\ :\\ abs\\ \\(f\\ x\\ \\-\\ L\\)\\ <\\ half\\ ε\\ :=\\ h1\\.right\\ x\\ hx\\ hd1', 1, 1, 'hfε', 1, 'c13-hfε'),
    (LIMITS, '\\ \\ \\ \\ \\ \\ have\\ hgε\\ :\\ abs\\ \\(g\\ x\\ \\-\\ M\\)\\ <\\ half\\ ε\\ :=\\ h2\\.right\\ x\\ hx\\ hd2', '\\ \\ \\ \\ \\ \\ have\\ hgε\\ :\\ abs\\ \\(g\\ x\\ \\-\\ M\\)\\ <\\ half\\ ε\\ :=\\ h2\\.right\\ x\\ hx\\ hd2', 1, 1, 'hgε', 1, 'c13-hgε'),
    (LIMITS, '\\ \\ \\ \\ \\ \\ have\\ hsum\\ :\\ abs\\ \\(f\\ x\\ \\-\\ L\\)\\ \\+\\ abs\\ \\(g\\ x\\ \\-\\ M\\)\\ <\\ half\\ ε\\ \\+\\ half\\ ε\\ :=', '\\ \\ \\ \\ \\ \\ have\\ hsum\\ :\\ abs\\ \\(f\\ x\\ \\-\\ L\\)\\ \\+\\ abs\\ \\(g\\ x\\ \\-\\ M\\)\\ <\\ half\\ ε\\ \\+\\ half\\ ε\\ :=', 1, 1, 'hsum', 1, 'c13-hsum'),
    (LIMITS, '\\ \\ \\ \\ \\ \\ have\\ htri\\ :\\ abs\\ \\(f\\ x\\ \\+\\ g\\ x\\ \\-\\ \\(L\\ \\+\\ M\\)\\)\\ ≤', '\\ \\ \\ \\ \\ \\ have\\ htri\\ :\\ abs\\ \\(f\\ x\\ \\+\\ g\\ x\\ \\-\\ \\(L\\ \\+\\ M\\)\\)\\ ≤', 1, 1, 'htri', 1, 'c13-htri'),
    (LIMITS, '/\\-\\-\\ 極限對取負封閉。\\ \\-/', '\\ \\ \\ \\ \\ \\ exact\\ lt_of_le_of_lt\\ htri\\ hsum', -1, 1, 'htri', 1, 'c13-htri2'),
    (LIMITS, '/\\-\\-\\ 極限對取負封閉。\\ \\-/', '\\ \\ \\ \\ \\ \\ exact\\ lt_of_le_of_lt\\ htri\\ hsum', -1, 1, 'htri', 1, 'c13-htri2'),
])

mblk('c_deriv', [
    (LIMITS, ("/\\-\\-\\ `f`\\ 在\\ `a`\\ 的導數為\\ `f'`（差商的\\ ε\\-δ\\ 極限）。\\ \\-/", "/\\-\\-\\ `f`\\ 在\\ `a`\\ 的導數為\\ `f'`（差商的\\ ε\\-δ\\ 極限）。\\ \\-/", 1, 1), ('\\ \\ \\ \\ \\(by\\ intro\\ h;\\ exact\\ hx\\ \\(Ring\\.sub_eq_zero\\ h\\)\\)\\)\\.symm', '\\ \\ \\ \\ \\(by\\ intro\\ h;\\ exact\\ hx\\ \\(Ring\\.sub_eq_zero\\ h\\)\\)\\)\\.symm', 1, 1)),
], [
    (LIMITS, "def\\ HasDerivAt\\ \\(f\\ :\\ F\\ →\\ F\\)\\ \\(a\\ f'\\ :\\ F\\)\\ :\\ Prop\\ :=", "def\\ HasDerivAt\\ \\(f\\ :\\ F\\ →\\ F\\)\\ \\(a\\ f'\\ :\\ F\\)\\ :\\ Prop\\ :=", 1, 1, 'HasDerivAt', 1, 'c14-HasDerivAt'),
    (LIMITS, "def\\ HasDerivAt\\ \\(f\\ :\\ F\\ →\\ F\\)\\ \\(a\\ f'\\ :\\ F\\)\\ :\\ Prop\\ :=", "def\\ HasDerivAt\\ \\(f\\ :\\ F\\ →\\ F\\)\\ \\(a\\ f'\\ :\\ F\\)\\ :\\ Prop\\ :=", 1, 1, 'f', 1, 'c14-f'),
    (LIMITS, "def\\ HasDerivAt\\ \\(f\\ :\\ F\\ →\\ F\\)\\ \\(a\\ f'\\ :\\ F\\)\\ :\\ Prop\\ :=", "def\\ HasDerivAt\\ \\(f\\ :\\ F\\ →\\ F\\)\\ \\(a\\ f'\\ :\\ F\\)\\ :\\ Prop\\ :=", 1, 1, 'a', 1, 'c14-a'),
    (LIMITS, "def\\ HasDerivAt\\ \\(f\\ :\\ F\\ →\\ F\\)\\ \\(a\\ f'\\ :\\ F\\)\\ :\\ Prop\\ :=", "def\\ HasDerivAt\\ \\(f\\ :\\ F\\ →\\ F\\)\\ \\(a\\ f'\\ :\\ F\\)\\ :\\ Prop\\ :=", 1, 1, 'F', 1, 'c14-F'),
    (LIMITS, 'theorem\\ deriv_const\\ \\(c\\ a\\ :\\ F\\)\\ :\\ HasDerivAt\\ \\(fun\\ _\\ =>\\ c\\)\\ a\\ 0\\ :=\\ by', 'theorem\\ deriv_const\\ \\(c\\ a\\ :\\ F\\)\\ :\\ HasDerivAt\\ \\(fun\\ _\\ =>\\ c\\)\\ a\\ 0\\ :=\\ by', 1, 1, 'c', 1, 'c14-c'),
    (LIMITS, 'theorem\\ deriv_const\\ \\(c\\ a\\ :\\ F\\)\\ :\\ HasDerivAt\\ \\(fun\\ _\\ =>\\ c\\)\\ a\\ 0\\ :=\\ by', 'theorem\\ deriv_const\\ \\(c\\ a\\ :\\ F\\)\\ :\\ HasDerivAt\\ \\(fun\\ _\\ =>\\ c\\)\\ a\\ 0\\ :=\\ by', 1, 1, 'a', 1, 'c14-ca'),
    (LIMITS, 'theorem\\ deriv_id\\ \\(a\\ :\\ F\\)\\ :\\ HasDerivAt\\ \\(fun\\ x\\ =>\\ x\\)\\ a\\ 1\\ :=\\ by', 'theorem\\ deriv_id\\ \\(a\\ :\\ F\\)\\ :\\ HasDerivAt\\ \\(fun\\ x\\ =>\\ x\\)\\ a\\ 1\\ :=\\ by', 1, 1, 'a', 1, 'c14-ia'),
    (LIMITS, '\\ \\ exact\\ \\(Field\\.div_self\\ \\(x\\ \\-\\ a\\)', '\\ \\ intro\\ x\\ hx', -1, 1, 'x', 1, 'c14-x'),
    (LIMITS, "def\\ HasDerivAt\\ \\(f\\ :\\ F\\ →\\ F\\)\\ \\(a\\ f'\\ :\\ F\\)\\ :\\ Prop\\ :=", "def\\ HasDerivAt\\ \\(f\\ :\\ F\\ →\\ F\\)\\ \\(a\\ f'\\ :\\ F\\)\\ :\\ Prop\\ :=", 1, 1, "f'", 1, 'c14-fp'),
])

mblk('c_cont', [
    (LIMITS, ('/\\-\\-\\ 函數在\\ `a`\\ 連續。\\ \\-/', '/\\-\\-\\ 函數在\\ `a`\\ 連續。\\ \\-/', 1, 1), ('\\ \\ lim_id\\ a', '\\ \\ lim_id\\ a', 1, 1)),
], [
    (LIMITS, 'def\\ ContinuousAt\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ :\\ Prop\\ :=', 'def\\ ContinuousAt\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ :\\ Prop\\ :=', 1, 1, 'ContinuousAt', 1, 'c15-ContinuousAt'),
    (LIMITS, 'def\\ ContinuousAt\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ :\\ Prop\\ :=', 'def\\ ContinuousAt\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ :\\ Prop\\ :=', 1, 1, 'f', 1, 'c15-f'),
    (LIMITS, 'def\\ ContinuousAt\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ :\\ Prop\\ :=', 'def\\ ContinuousAt\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ :\\ Prop\\ :=', 1, 1, 'a', 1, 'c15-a'),
    (LIMITS, 'def\\ ContinuousAt\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ :\\ Prop\\ :=', 'def\\ ContinuousAt\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ :\\ Prop\\ :=', 1, 1, 'F', 1, 'c15-F'),
    (LIMITS, 'def\\ ContinuousOn\\ \\(f\\ :\\ F\\ →\\ F\\)\\ \\(a\\ b\\ :\\ F\\)\\ :\\ Prop\\ :=', 'def\\ ContinuousOn\\ \\(f\\ :\\ F\\ →\\ F\\)\\ \\(a\\ b\\ :\\ F\\)\\ :\\ Prop\\ :=', 1, 1, 'ContinuousOn', 1, 'c15-ContinuousOn'),
    (LIMITS, 'def\\ ContinuousOn\\ \\(f\\ :\\ F\\ →\\ F\\)\\ \\(a\\ b\\ :\\ F\\)\\ :\\ Prop\\ :=', 'def\\ ContinuousOn\\ \\(f\\ :\\ F\\ →\\ F\\)\\ \\(a\\ b\\ :\\ F\\)\\ :\\ Prop\\ :=', 1, 1, 'f', 1, 'c15-f2'),
    (LIMITS, 'def\\ ContinuousOn\\ \\(f\\ :\\ F\\ →\\ F\\)\\ \\(a\\ b\\ :\\ F\\)\\ :\\ Prop\\ :=', 'def\\ ContinuousOn\\ \\(f\\ :\\ F\\ →\\ F\\)\\ \\(a\\ b\\ :\\ F\\)\\ :\\ Prop\\ :=', 1, 1, 'a', 1, 'c15-a2'),
    (LIMITS, 'def\\ ContinuousOn\\ \\(f\\ :\\ F\\ →\\ F\\)\\ \\(a\\ b\\ :\\ F\\)\\ :\\ Prop\\ :=', 'def\\ ContinuousOn\\ \\(f\\ :\\ F\\ →\\ F\\)\\ \\(a\\ b\\ :\\ F\\)\\ :\\ Prop\\ :=', 1, 1, 'b', 1, 'c15-b'),
    (LIMITS, 'theorem\\ continuousAt_const\\ \\(c\\ :\\ F\\)\\ \\(a\\ :\\ X\\)\\ :\\ ContinuousAt\\ \\(fun\\ _\\ :\\ X\\ =>\\ c\\)\\ a\\ :=', 'theorem\\ continuousAt_const\\ \\(c\\ :\\ F\\)\\ \\(a\\ :\\ X\\)\\ :\\ ContinuousAt\\ \\(fun\\ _\\ :\\ X\\ =>\\ c\\)\\ a\\ :=', 1, 1, 'c', 1, 'c15-c'),
    (LIMITS, 'theorem\\ continuousAt_const\\ \\(c\\ :\\ F\\)\\ \\(a\\ :\\ X\\)\\ :\\ ContinuousAt\\ \\(fun\\ _\\ :\\ X\\ =>\\ c\\)\\ a\\ :=', 'theorem\\ continuousAt_const\\ \\(c\\ :\\ F\\)\\ \\(a\\ :\\ X\\)\\ :\\ ContinuousAt\\ \\(fun\\ _\\ :\\ X\\ =>\\ c\\)\\ a\\ :=', 1, 1, 'a', 1, 'c15-ca'),
    (LIMITS, 'def\\ ContinuousAt\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ :\\ Prop\\ :=', 'def\\ ContinuousAt\\ \\(f\\ :\\ X\\ →\\ F\\)\\ \\(a\\ :\\ X\\)\\ :\\ Prop\\ :=', 1, 1, 'X', 1, 'c15-X'),
])

mblk('c_evt', [
    (REALANALYSIS, ('theorem\\ EVT\\ \\{f\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ :\\ Real\\}', 'theorem\\ EVT\\ \\{f\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ :\\ Real\\}', 1, 1), ('\\ \\ \\ \\ rw\\ \\[hx\\];\\ exact\\ hM\\.left\\ \\(f\\ y\\)\\ ⟨y,\\ hay,\\ hyb,\\ rfl⟩⟩', '\\ \\ \\ \\ rw\\ \\[hx\\];\\ exact\\ hM\\.left\\ \\(f\\ y\\)\\ ⟨y,\\ hay,\\ hyb,\\ rfl⟩⟩', 1, 1)),
], [
    (REALANALYSIS, 'theorem\\ EVT\\ \\{f\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ :\\ Real\\}', 'theorem\\ EVT\\ \\{f\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ :\\ Real\\}', 1, 1, 'f', 1, 'c16-f'),
    (REALANALYSIS, 'theorem\\ EVT\\ \\{f\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ :\\ Real\\}', 'theorem\\ EVT\\ \\{f\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ :\\ Real\\}', 1, 1, 'a', 1, 'c16-a'),
    (REALANALYSIS, 'theorem\\ EVT\\ \\{f\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ :\\ Real\\}', 'theorem\\ EVT\\ \\{f\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ :\\ Real\\}', 1, 1, 'b', 1, 'c16-b'),
    (REALANALYSIS, '\\ \\ \\ \\ ∃\\ x,\\ a\\ ≤\\ x\\ ∧\\ x\\ ≤\\ b\\ ∧\\ ∀\\ y,\\ a\\ ≤\\ y\\ →\\ y\\ ≤\\ b\\ →\\ f\\ y\\ ≤\\ f\\ x\\ :=\\ by', '\\ \\ \\ \\ \\(hab\\ :\\ a\\ ≤\\ b\\)\\ \\(hcont\\ :\\ ContinuousOn\\ f\\ a\\ b\\)\\ :', -1, 1, 'hab', 1, 'c16-hab'),
    (REALANALYSIS, '\\ \\ \\ \\ ∃\\ x,\\ a\\ ≤\\ x\\ ∧\\ x\\ ≤\\ b\\ ∧\\ ∀\\ y,\\ a\\ ≤\\ y\\ →\\ y\\ ≤\\ b\\ →\\ f\\ y\\ ≤\\ f\\ x\\ :=\\ by', '\\ \\ \\ \\ \\(hab\\ :\\ a\\ ≤\\ b\\)\\ \\(hcont\\ :\\ ContinuousOn\\ f\\ a\\ b\\)\\ :', -1, 1, 'hcont', 1, 'c16-hcont'),
    (REALANALYSIS, '\\ \\ \\ \\ ∃\\ x,\\ a\\ ≤\\ x\\ ∧\\ x\\ ≤\\ b\\ ∧\\ ∀\\ y,\\ a\\ ≤\\ y\\ →\\ y\\ ≤\\ b\\ →\\ f\\ y\\ ≤\\ f\\ x\\ :=\\ by', '\\ \\ \\ \\ ∃\\ x,\\ a\\ ≤\\ x\\ ∧\\ x\\ ≤\\ b\\ ∧\\ ∀\\ y,\\ a\\ ≤\\ y\\ →\\ y\\ ≤\\ b\\ →\\ f\\ y\\ ≤\\ f\\ x\\ :=\\ by', 1, 1, 'x', 1, 'c16-x'),
])

mblk('c_mvt', [
    (REALANALYSIS, ("theorem\\ MVT\\ \\{f\\ f'\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ :\\ Real\\}", "theorem\\ MVT\\ \\{f\\ f'\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ :\\ Real\\}", 1, 1), ('/\\-\\-\\ \\*\\*中間值定理\\*\\*：`f`\\ 在\\ `\\[a,b\\]`\\ 連續、`f\\ a\\ ≤\\ c\\ ≤\\ f\\ b`，則存在\\ `x\\ ∈\\ \\[a,b\\]`\\ 使\\ `f\\ x\\ =\\ c`。\\ \\-/', '\\ \\ \\ \\ exact\\ hh', -1, 1)),
], [
    (REALANALYSIS, "theorem\\ MVT\\ \\{f\\ f'\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ :\\ Real\\}", "theorem\\ MVT\\ \\{f\\ f'\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ :\\ Real\\}", 1, 1, 'f', 1, 'c17-f'),
    (REALANALYSIS, "theorem\\ MVT\\ \\{f\\ f'\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ :\\ Real\\}", "theorem\\ MVT\\ \\{f\\ f'\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ :\\ Real\\}", 1, 1, 'a', 1, 'c17-a'),
    (REALANALYSIS, "theorem\\ MVT\\ \\{f\\ f'\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ :\\ Real\\}", "theorem\\ MVT\\ \\{f\\ f'\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ :\\ Real\\}", 1, 1, 'b', 1, 'c17-b'),
    (REALANALYSIS, '\\ \\ \\ \\ \\(hab\\ :\\ a\\ <\\ b\\)\\ \\(hcont\\ :\\ ContinuousOn\\ f\\ a\\ b\\)', '\\ \\ \\ \\ \\(hab\\ :\\ a\\ <\\ b\\)\\ \\(hcont\\ :\\ ContinuousOn\\ f\\ a\\ b\\)', 1, 1, 'hab', 1, 'c17-hab'),
    (REALANALYSIS, '\\ \\ \\ \\ \\(hab\\ :\\ a\\ <\\ b\\)\\ \\(hcont\\ :\\ ContinuousOn\\ f\\ a\\ b\\)', '\\ \\ \\ \\ \\(hab\\ :\\ a\\ <\\ b\\)\\ \\(hcont\\ :\\ ContinuousOn\\ f\\ a\\ b\\)', 1, 1, 'hcont', 1, 'c17-hcont'),
    (REALANALYSIS, "\\ \\ \\ \\ \\(hdiff\\ :\\ ∀\\ x,\\ a\\ <\\ x\\ →\\ x\\ <\\ b\\ →\\ HasDerivAt\\ f\\ x\\ \\(f'\\ x\\)\\)\\ :", "\\ \\ \\ \\ \\(hdiff\\ :\\ ∀\\ x,\\ a\\ <\\ x\\ →\\ x\\ <\\ b\\ →\\ HasDerivAt\\ f\\ x\\ \\(f'\\ x\\)\\)\\ :", 1, 1, 'hdiff', 1, 'c17-hdiff'),
    (REALANALYSIS, "\\ \\ \\ \\ ∃\\ c,\\ a\\ <\\ c\\ ∧\\ c\\ <\\ b\\ ∧\\ f'\\ c\\ =\\ \\(f\\ b\\ \\-\\ f\\ a\\)\\ /\\ \\(b\\ \\-\\ a\\)\\ :=\\ by", "\\ \\ \\ \\ ∃\\ c,\\ a\\ <\\ c\\ ∧\\ c\\ <\\ b\\ ∧\\ f'\\ c\\ =\\ \\(f\\ b\\ \\-\\ f\\ a\\)\\ /\\ \\(b\\ \\-\\ a\\)\\ :=\\ by", 1, 1, 'c', 1, 'c17-c'),
    (REALANALYSIS, "theorem\\ MVT\\ \\{f\\ f'\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ :\\ Real\\}", "theorem\\ MVT\\ \\{f\\ f'\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ :\\ Real\\}", 1, 1, "f'", 1, 'c17-fp'),
])

mblk('c_ivt', [
    (REALANALYSIS, ('theorem\\ IVT\\ \\{f\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ c\\ :\\ Real\\}', 'theorem\\ IVT\\ \\{f\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ c\\ :\\ Real\\}', 1, 1), ('\\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ ⟨le_trans\\ a\\ s\\ x\\ hSA\\ \\(le_of_lt\\ hsx\\),\\ hxbound,\\ hfxc⟩', '\\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ \\ ⟨le_trans\\ a\\ s\\ x\\ hSA\\ \\(le_of_lt\\ hsx\\),\\ hxbound,\\ hfxc⟩', 1, 1)),
], [
    (REALANALYSIS, 'theorem\\ IVT\\ \\{f\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ c\\ :\\ Real\\}', 'theorem\\ IVT\\ \\{f\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ c\\ :\\ Real\\}', 1, 1, 'f', 1, 'c18-f'),
    (REALANALYSIS, 'theorem\\ IVT\\ \\{f\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ c\\ :\\ Real\\}', 'theorem\\ IVT\\ \\{f\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ c\\ :\\ Real\\}', 1, 1, 'a', 1, 'c18-a'),
    (REALANALYSIS, 'theorem\\ IVT\\ \\{f\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ c\\ :\\ Real\\}', 'theorem\\ IVT\\ \\{f\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ c\\ :\\ Real\\}', 1, 1, 'b', 1, 'c18-b'),
    (REALANALYSIS, 'theorem\\ IVT\\ \\{f\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ c\\ :\\ Real\\}', 'theorem\\ IVT\\ \\{f\\ :\\ Real\\ →\\ Real\\}\\ \\{a\\ b\\ c\\ :\\ Real\\}', 1, 1, 'c', 1, 'c18-c'),
    (REALANALYSIS, '\\ \\ \\ \\ \\(hfa\\ :\\ f\\ a\\ ≤\\ c\\)\\ \\(hfc\\ :\\ c\\ ≤\\ f\\ b\\)\\ :', '\\ \\ \\ \\ \\(hab\\ :\\ a\\ ≤\\ b\\)\\ \\(hcont\\ :\\ ContinuousOn\\ f\\ a\\ b\\)', -1, 1, 'hab', 1, 'c18-hab'),
    (REALANALYSIS, '\\ \\ \\ \\ \\(hfa\\ :\\ f\\ a\\ ≤\\ c\\)\\ \\(hfc\\ :\\ c\\ ≤\\ f\\ b\\)\\ :', '\\ \\ \\ \\ \\(hab\\ :\\ a\\ ≤\\ b\\)\\ \\(hcont\\ :\\ ContinuousOn\\ f\\ a\\ b\\)', -1, 1, 'hcont', 1, 'c18-hcont'),
    (REALANALYSIS, '\\ \\ \\ \\ \\(hfa\\ :\\ f\\ a\\ ≤\\ c\\)\\ \\(hfc\\ :\\ c\\ ≤\\ f\\ b\\)\\ :', '\\ \\ \\ \\ \\(hfa\\ :\\ f\\ a\\ ≤\\ c\\)\\ \\(hfc\\ :\\ c\\ ≤\\ f\\ b\\)\\ :', 1, 1, 'hfa', 1, 'c18-hfa'),
    (REALANALYSIS, '\\ \\ \\ \\ \\(hfa\\ :\\ f\\ a\\ ≤\\ c\\)\\ \\(hfc\\ :\\ c\\ ≤\\ f\\ b\\)\\ :', '\\ \\ \\ \\ \\(hfa\\ :\\ f\\ a\\ ≤\\ c\\)\\ \\(hfc\\ :\\ c\\ ≤\\ f\\ b\\)\\ :', 1, 1, 'hfc', 1, 'c18-hfc'),
    (REALANALYSIS, '\\ \\ \\ \\ ∃\\ x,\\ a\\ ≤\\ x\\ ∧\\ x\\ ≤\\ b\\ ∧\\ f\\ x\\ =\\ c\\ :=\\ by', '\\ \\ \\ \\ ∃\\ x,\\ a\\ ≤\\ x\\ ∧\\ x\\ ≤\\ b\\ ∧\\ f\\ x\\ =\\ c\\ :=\\ by', 1, 1, 'x', 1, 'c18-x'),
])

# --------------------------------------------------------------- vars
V = P.vars
M = lambda mid, *t: P.var(mid, *t)

M('c0-Real', 'Real', 'role-builtin', 'Type',
  'axiom Real : Type —— 實數型別本身', '整個微積分層的基礎型別')
M('c0-LOF', 'LinearOrderedField', 'role-builtin', 'Type → Type',
  'class LinearOrderedField (F : Type) extends Field F, LE F', '把「域」與「序」綁在一起的類別')
M('c0-F', 'F', 'role-pi', 'Type', 'class LinearOrderedField 的類別參數', '序公理的取值型別')
M('c0-inst', 'instLinearOrderedFieldReal', 'role-builtin', 'LinearOrderedField Real',
  'axiom instLinearOrderedFieldReal —— 實數的有序域結構', '提供 Real 的 Field / LE 實例')

M('c1-natCast', 'natCast', 'role-builtin', 'Nat → Real',
  'noncomputable def natCast : Nat → Real（遞迴定義）', '自然數嵌入實數；零新公理')
M('c1-Nat', 'Nat', 'role-builtin', 'Type', 'natCast 的定義域', '被嵌入的自然數')
M('c1-OfNat', 'OfNat', 'role-builtin', 'Type', '核心的字面值類別', '提供 Real 的「2」字面值')
M('c1-Real', 'Real', 'role-builtin', 'Type', 'axiom Real : Type', 'OfNat Real 2 的容器型別')
M('c1-two', '2', 'role-builtin', 'OfNat Real 2', 'natCast 2 —— 字面值 2', '由 natCast 提供')
M('c1-completeness', 'completeness', 'role-builtin',
  '(Set Real) → ((∃ x, x ∈ s) → (∃ b, ∀ x ∈ s, x ≤ b) → ∃ L, …)',
  'axiom completeness —— Dedekind 完備性', '本層第三條公理；Archimedean 與 √2 都靠它')
M('c1-s', 's', 'role-pe', 'Set Real', 'axiom completeness 的第一個參數——待取上界的集合',
  '非空、有上界 → 存在最小上界')

M('c2-LT', 'LT', 'role-builtin', 'Type → Type', 'instance : LT F', '用 ≤ 與 ≠ 定義出嚴格序 <')
M('c2-a', 'a', 'role-pe', 'F', 'instance : LT F 的參數', '被比較的元素')
M('c2-b', 'b', 'role-pe', 'F', 'instance : LT F 的參數', '被比較的元素')
M('c2-la', 'a', 'role-pi', 'F', 'theorem le_of_lt {a b : F} 的隱式參數', 'a ≤ b 的左邊')
M('c2-lb', 'b', 'role-pi', 'F', 'theorem le_of_lt 的隱式參數', 'a ≤ b 的右邊')
M('c2-lh', 'h', 'role-pe', 'a < b', 'theorem le_of_lt 的顯式假設', 'h.left —— 非嚴格序的左投影')
M('c2-ia', 'a', 'role-pe', 'F', 'theorem lt_irrefl (a : F) 的顯式參數', '¬ a < a 的元素')
M('c2-ih', 'h', 'role-lambda', 'a < a', 'fun h => h.right rfl 的 lambda 參數',
  'h.right —— 取出 a ≠ a 的部分')
M('c2-F', 'F', 'role-pi', 'Type', 'background variable {F : Type} [LinearOrderedField F]',
  '本章所有定理的隱式型別參數')
M('c2-ra', 'a', 'role-pe', 'F', 'theorem add_le_add_right 的第一個顯式參數', 'a ≤ b 的左邊')
M('c2-rb', 'b', 'role-pe', 'F', 'theorem add_le_add_right 的第二個顯式參數', 'a ≤ b 的右邊')
M('c2-rh', 'h', 'role-pe', 'a ≤ b', 'theorem add_le_add_right 的顯式假設', '被平移的不等式')
M('c2-rc', 'c', 'role-pe', 'F', 'theorem add_le_add_right 的第三個顯式參數——平移量', 'a + c ≤ b + c 的加數')
M('c2-na', 'a', 'role-pe', 'F', 'theorem neg_nonneg 的顯式參數', 'a ≤ 0 的元素')
M('c2-nh', 'h', 'role-pe', 'a ≤ 0', 'theorem neg_nonneg 的顯式假設', '推出 0 ≤ -a')
M('c2-ma', 'a', 'role-pe', 'F', 'theorem mul_le_mul_right 的第一個顯式參數', 'a ≤ b 的左邊')
M('c2-mb', 'b', 'role-pe', 'F', 'theorem mul_le_mul_right 的第二個顯式參數', 'a ≤ b 的右邊')
M('c2-mc', 'c', 'role-pe', 'F', 'theorem mul_le_mul_right 的第三個顯式參數——乘數', 'a * c ≤ b * c 的乘數')
M('c2-mh', 'h', 'role-pe', 'a ≤ b', 'theorem mul_le_mul_right 的顯式假設', '被乘的不等式')
M('c2-mhc', 'hc', 'role-pe', '0 ≤ c', 'theorem mul_le_mul_right 的第二個假設——乘數非負', '保序的必要條件')
M('c2-nna', 'a', 'role-pe', 'F', 'theorem mul_nonneg 的第一個顯式參數', '0 ≤ a 的元素')
M('c2-nnb', 'b', 'role-pe', 'F', 'theorem mul_nonneg 的第二個顯式參數', '0 ≤ b 的元素')
M('c2-nnha', 'ha', 'role-pe', '0 ≤ a', 'theorem mul_nonneg 的第一個假設', '推出 0 ≤ a * b')
M('c2-nnhb', 'hb', 'role-pe', '0 ≤ b', 'theorem mul_nonneg 的第二個假設', '推出 0 ≤ a * b')
M('c2-pa', 'a', 'role-pe', 'F', 'theorem mul_pos 的第一個顯式參數', '0 < a 的元素')
M('c2-pb', 'b', 'role-pe', 'F', 'theorem mul_pos 的第二個顯式參數', '0 < b 的元素')
M('c2-pha', 'ha', 'role-pe', '0 < a', 'theorem mul_pos 的第一個假設', '推出 0 < a * b')
M('c2-phb', 'hb', 'role-pe', '0 < b', 'theorem mul_pos 的第二個假設', '推出 0 < a * b')
M('c2-qa', 'a', 'role-pe', 'F', 'theorem add_nonneg 的第一個顯式參數', '0 ≤ a 的元素')
M('c2-qb', 'b', 'role-pe', 'F', 'theorem add_nonneg 的第二個顯式參數', '0 ≤ b 的元素')
M('c2-qha', 'ha', 'role-pe', '0 ≤ a', 'theorem add_nonneg 的第一個假設', '推出 0 ≤ a + b')
M('c2-qhb', 'hb', 'role-pe', '0 ≤ b', 'theorem add_nonneg 的第二個假設', '推出 0 ≤ a + b')

M('c3-a', 'a', 'role-pe', 'F', 'theorem eq_zero_of_add_self (a : F) 的顯式參數', 'a + a = 0 的元素')
M('c3-h', 'h', 'role-pe', 'a + a = 0', 'theorem eq_zero_of_add_self 的顯式假設', '推出 a = 0')
M('c3-F', 'F', 'role-pi', 'Type', 'background variable {F : Type} [LinearOrderedField F]', '型別參數')
M('c3-sqh', 'h', 'role-case', '0 ≤ a', 'cases le_total 0 a 的 inl 分支綁定', '推出 0 ≤ a * a')
M('c3-sa', 'a', 'role-pe', 'F', 'theorem sq_nonneg (a : F) 的顯式參數', '被平方的元素')
M('c3-sF', 'F', 'role-pi', 'Type', 'background variable', '型別參數')

M('c4-n', 'n', 'role-pe', 'Nat', 'theorem natCast_nonneg (n : Nat) 的顯式參數', '被嵌入的自然數')
M('c4-pn', 'n', 'role-pe', 'Nat', 'theorem natCast_pos 的第一個顯式參數', '被嵌入的自然數')
M('c4-ph', 'h', 'role-pe', '0 < n', 'theorem natCast_pos 的顯式假設', '推出 0 < natCast n')
M('c4-m', 'm', 'role-pe', 'Nat', 'theorem natCast_add 的第一個顯式參數', 'natCast (m + n) 的加數')
M('c4-n2', 'n', 'role-pe', 'Nat', 'theorem natCast_add 的第二個顯式參數', 'natCast (m + n) 的加數')
M('c4-mm', 'm', 'role-pe', 'Nat', 'theorem natCast_mul 的第一個顯式參數', 'natCast (m * n) 的因子')
M('c4-nn', 'n', 'role-pe', 'Nat', 'theorem natCast_mul 的第二個顯式參數', 'natCast (m * n) 的因子')
M('c4-km', 'm', 'role-pe', 'Nat', 'theorem natCast_le_natCast 的第一個顯式參數', 'm ≤ n 的左邊')
M('c4-kn', 'n', 'role-pe', 'Nat', 'theorem natCast_le_natCast 的第二個顯式參數', 'm ≤ n 的右邊')
M('c4-kh', 'h', 'role-pe', 'm ≤ n', 'theorem natCast_le_natCast 的顯式假設', '推出 natCast m ≤ natCast n')
M('c4-im', 'm', 'role-pe', 'Nat', 'theorem natCast_inj 的第一個顯式參數', 'natCast m = natCast n 的左邊')
M('c4-in', 'n', 'role-pe', 'Nat', 'theorem natCast_inj 的第二個顯式參數', 'natCast m = natCast n 的右邊')
M('c4-ih', 'h', 'role-pe', 'natCast m = natCast n', 'theorem natCast_inj 的顯式假設', '推出 m = n')
M('c4-one', 'natCast', 'role-builtin', 'Nat → Real', 'theorem natCast_one 的被證者', 'natCast 1 = 1')
M('c4-pair', 'natCast', 'role-builtin', 'Nat → Real', 'theorem inv_natCast_pair 的被證者',
  'inv (natCast 2) + inv (natCast 2) = 1')

M('c5-x', 'x', 'role-pe', 'Real', 'theorem archimedean (x : Real) 的顯式參數', '待證明有上界的實數')
M('c5-h0', 'h0', 'role-case', '0 ≤ x', 'cases le_total x 0 的 inr 分支綁定', '推出 0 ≤ x')
M('c5-comp', 'completeness', 'role-builtin', 'axiom completeness',
  '對集合 {y | ∃ n, y = natCast n ∧ y ≤ x} 使用完備性', 'Archimedean 性質的引擎')
M('c5-L', 'L', 'role-lambda', 'Real', 'cases completeness … with | intro L hL 的分支綁定', '最小上界 L')
M('c5-hL', 'hL', 'role-lambda', '最小上界的兩個性質', 'cases completeness 的分支綁定',
  'hL.left —— 上界性；hL.right —— 最小性')
M('c5-h1', 'h1', 'role-local', 'L - 1 ≤ L', 'have h1 的局部事實', 'L - 1 < L 的非嚴格部分')
M('c5-hLt', 'hLt', 'role-local', 'L - 1 < L', 'have hLt 的局部事實', '用於反證 L - 1 是上界')
M('c5-hnotub', 'hnotub', 'role-local', '¬ ∀ y ∈ S, y ≤ L - 1', 'have hnotub 的局部事實',
  '反證：L - 1 不是上界')
M('c5-hex', 'hex', 'role-local', '∃ y, y ∈ S ∧ ¬ y ≤ L - 1', 'not_forall.mp hnotub 的輸出',
  '由排中律取得反例 y')
M('c5-y', 'y', 'role-lambda', 'Real', 'cases hex with | intro y hy 的分支綁定', '反例元素')
M('c5-hyS', 'hyS', 'role-local', '∃ n, y = natCast n ∧ y ≤ x', '(not_imp.mp hy).left',
  '反例 y 必在 S 裡')
M('c5-hny', 'hny', 'role-local', '¬ y ≤ L - 1', '(not_imp.mp hy).right', '反例 y 超出 L - 1')
M('c5-n', 'n', 'role-lambda', 'Nat', 'cases hyS with | intro n hn 的分支綁定', 'y 對應的自然數')
M('c5-hup', 'hup', 'role-local', 'L < natCast (n + 1)', 'have hup 的局部事實', '推出 natCast (n+1) > x')
M('c5-em', 'em', 'role-builtin', 'axiom em', 'cases em (x = natCast (n + 1))',
  '排中律：x 等於 natCast (n+1) 或不等')
M('c5-heq', "heq'", 'role-case', 'x = natCast (n + 1)', 'cases em 的 inl 分支綁定', 'x 恰是 natCast (n+1)')
M('c5-hx', 'hx', 'role-local', 'x + 1 = natCast (n + 2)', 'have hx 的局部事實', '把 n+2 換成 x+1')
M('c5-lao', 'lt_add_one', 'role-builtin', '∀ a, a < a + 1', 'theorem lt_add_one x', '推出 x < x + 1')

M('c6-a', 'a', 'role-pe', 'F', 'theorem sub_lt_self (a ε : F) 的第一個顯式參數', '被減的數')
M('c6-eps', 'ε', 'role-pe', 'F', 'theorem sub_lt_self 的第二個顯式參數——正數', '要減去的量')
M('c6-heps', 'hε', 'role-pe', '0 < ε', 'theorem sub_lt_self 的顯式假設', 'ε 為正')
M('c6-s', 's', 'role-pi', 'Set Real', 'theorem exists_lt_of_sup {s : Set Real} 的隱式參數', '待逼近的集合')
M('c6-L', 'L', 'role-pi', 'Real', 'theorem exists_lt_of_sup {L ε : Real} 的隱式參數', '最小上界')
M('c6-eps2', 'ε', 'role-pi', 'Real', 'theorem exists_lt_of_sup {L ε : Real} 的隱式參數', '逼近的精度')
M('c6-heps2', 'hε', 'role-pe', '0 < ε', 'theorem exists_lt_of_sup 的顯式假設', 'ε 為正')
M('c6-hL', 'hL', 'role-pe',
  '(∀ x ∈ s, x ≤ L) ∧ (∀ b, (∀ x ∈ s, x ≤ b) → L ≤ b)',
  'theorem exists_lt_of_sup 的顯式參數——最小上界的兩個性質', '上界性與最小性')
M('c6-hcon', 'hcon', 'role-lambda', '¬ ∃ x, x ∈ s ∧ L - ε < x',
  'refine by_contra fun hcon => ?_ 的 lambda 參數', '反證：不存在逼近點')
M('c6-hub', 'hub', 'role-local', '∀ x ∈ s, x ≤ L - ε', 'have hub 的局部事實', '推出 L ≤ L - ε')
M('c6-hcon2', 'hcon2', 'role-local', 'L ≤ L - ε', 'have hcon2 的局部事實', '與 L - ε < L 矛盾')
M('c6-sls', 'sub_lt_self', 'role-builtin', '∀ a ε, 0 < ε → a - ε < a',
  'theorem sub_lt_self hε', '推出矛盾')

M('c7-Real', 'Real', 'role-builtin', 'Type', 'axiom Real : Type', '實數型別')
M('c7-R2', 'Real', 'role-builtin', 'Type', 'theorem two_pos 的註記型別', '實數型別')
M('c7-a', 'a', 'role-pe', 'Real', 'theorem mul_two (a : Real) 的顯式參數', 'a * 2 = a + a 的元素')
M('c7-y', 'y', 'role-pi', 'Real', 'theorem two_lt_sq_of_le {y : Real} 的隱式參數', '平方的底數')
M('c7-h', 'h', 'role-pe', '2 ≤ y', 'theorem two_lt_sq_of_le 的顯式假設', '推出 2 < sq y')
M('c7-set', 'sqrtTwoSet', 'role-builtin', 'Set Real', 'def sqrtTwoSet : Set Real', '集合 {y | 0 ≤ y ∧ y² < 2}')

M('c8-L', 'L', 'role-lambda', 'Real', 'theorem sqrt2_exists 的存在量化變數', '所求的平方根')
M('c8-sq', 'sq', 'role-builtin', 'Real → Real', 'sq L = 2 的被平方者', '平方函數')
M('c8-h0S', 'h0S', 'role-local', '0 ∈ sqrtTwoSet', 'have h0S 的局部事實', '集合非空')
M('c8-sq2', 'sq', 'role-builtin', 'Real → Real', 'show sq 0 < 2 的被平方者', '0 的平方')
M('c8-hSne', 'hSne', 'role-local', '∃ x, x ∈ sqrtTwoSet', 'have hSne 的局部事實', '集合非空')
M('c8-hSbd', 'hSbd', 'role-local', '∃ b, ∀ y ∈ sqrtTwoSet, y ≤ b', 'have hSbd 的局部事實',
  '集合有上界（2 是上界）')
M('c8-y', 'y', 'role-lambda', 'Real', 'intro y hy 的量化變數', '任意元素')
M('c8-hy', 'hy', 'role-lambda', '0 ≤ y ∧ sq y < 2', 'intro y hy 的第二個參數', '元素的性質')
M('c8-comp', 'completeness', 'role-builtin', 'axiom completeness', 'cases completeness sqrtTwoSet …', '√2 存在的關鍵')
M('c8-set', 'sqrtTwoSet', 'role-builtin', 'Set Real', 'def sqrtTwoSet', '取上界的集合')
M('c8-L2', 'L', 'role-lambda', 'Real', 'cases completeness … with | intro L hL 的分支綁定', '最小上界')
M('c8-hL', 'hL', 'role-lambda', '最小上界的兩個性質', 'cases completeness 的分支綁定',
  'hL.left 上界性；hL.right 最小性')

M('c9-abs', 'abs', 'role-builtin', 'F → F', 'noncomputable def abs (x : F) : F', '絕對值')
M('c9-x', 'x', 'role-pe', 'F', 'def abs (x : F) 的顯式參數', '取絕對值的實數')
M('c9-F', 'F', 'role-pi', 'Type', 'background variable', '型別參數')
M('c9-onx', 'x', 'role-pe', 'F', 'theorem abs_of_nonneg (x : F) 的顯式參數', '非負的實數')
M('c9-onh', 'h', 'role-pe', '0 ≤ x', 'theorem abs_of_nonneg 的顯式假設', '推出 abs x = x')
M('c9-opx', 'x', 'role-pe', 'F', 'theorem abs_of_nonpos (x : F) 的顯式參數', '非正的實數')
M('c9-oph', 'h', 'role-pe', 'x ≤ 0', 'theorem abs_of_nonpos 的顯式假設', '推出 abs x = -x')
M('c9-anx', 'x', 'role-pe', 'F', 'theorem abs_neg (x : F) 的顯式參數', '取絕對值的實數')
M('c9-nnx', 'x', 'role-pe', 'F', 'theorem abs_nonneg (x : F) 的顯式參數', '絕對值非負')
M('c9-lax', 'x', 'role-pe', 'F', 'theorem le_abs_self (x : F) 的顯式參數', 'x ≤ abs x')
M('c9-nlx', 'x', 'role-pe', 'F', 'theorem neg_le_abs_self (x : F) 的顯式參數', '-x ≤ abs x')
M('c9-alx', 'x', 'role-pe', 'F', 'theorem abs_le {x y : F} 的第一個顯式參數', 'abs x ≤ y 的左邊')
M('c9-aly', 'y', 'role-pe', 'F', 'theorem abs_le 的第二個顯式參數', 'abs x ≤ y 的右邊')

M('c10-a', 'a', 'role-pe', 'F', 'theorem abs_triangle (a b : F) 的第一個顯式參數', '三角不等式的左項')
M('c10-b', 'b', 'role-pe', 'F', 'theorem abs_triangle 的第二個顯式參數', '三角不等式的右項')
M('c10-F', 'F', 'role-pi', 'Type', 'background variable', '型別參數')

M('c11-min', 'min', 'role-builtin', 'F → F → F', 'noncomputable def min (a b : F) : F', '較小者')
M('c11-a', 'a', 'role-pe', 'F', 'def min 的第一個顯式參數', '被比較的兩數之一')
M('c11-b', 'b', 'role-pe', 'F', 'def min 的第二個顯式參數', '被比較的兩數之一')
M('c11-F', 'F', 'role-pi', 'Type', 'background variable', '型別參數')
M('c11-mla', 'a', 'role-pe', 'F', 'theorem min_le_left (a b : F) 的第一個顯式參數', 'min a b ≤ a 的左邊')
M('c11-mlb', 'b', 'role-pe', 'F', 'theorem min_le_left 的第二個顯式參數', 'min a b ≤ a 的右邊')
M('c11-mra', 'a', 'role-pe', 'F', 'theorem min_le_right 的第一個顯式參數', 'min a b ≤ b 的左邊')
M('c11-mrb', 'b', 'role-pe', 'F', 'theorem min_le_right 的第二個顯式參數', 'min a b ≤ b 的右邊')
M('c11-lta', 'a', 'role-pe', 'F', 'theorem lt_min 的第一個顯式參數', 'a < min b c 的左邊')
M('c11-ltb', 'b', 'role-pe', 'F', 'theorem lt_min 的第二個顯式參數', 'min b c 的第一個引數')
M('c11-ltc', 'c', 'role-pe', 'F', 'theorem lt_min 的第三個顯式參數', 'min b c 的第二個引數')
M('c11-lthb', 'hb', 'role-pe', 'a < b', 'theorem lt_min 的第一個假設', 'a 小於兩個都小')
M('c11-lthc', 'hc', 'role-pe', 'a < c', 'theorem lt_min 的第二個假設', 'a 小於兩個都小')
M('c11-max', 'max', 'role-builtin', 'F → F → F', 'noncomputable def max (a b : F) : F', '較大者')
M('c11-mxa', 'a', 'role-pe', 'F', 'theorem le_max_left 的第一個顯式參數', 'a ≤ max a b 的左邊')
M('c11-mxb', 'b', 'role-pe', 'F', 'theorem le_max_left 的第二個顯式參數', 'a ≤ max a b 的右邊')
M('c11-half', 'half', 'role-builtin', 'F → F', 'noncomputable def half (ε : F) : F', 'ε 的一半')
M('c11-heps', 'ε', 'role-pe', 'F', 'def half (ε : F) 的顯式參數', '要被折半的量')
M('c11-hpeps', 'ε', 'role-pi', 'F', 'theorem half_pos {ε : F} 的隱式參數', '要折半的量')
M('c11-hph', 'h', 'role-pe', '0 < ε', 'theorem half_pos 的顯式假設', '推出 0 < half ε')
M('c11-haeps', 'ε', 'role-pe', 'F', 'theorem half_add (ε : F) 的顯式參數', '要折半的量')
M('c11-hseps', 'ε', 'role-pi', 'F', 'theorem half_lt_self {ε : F} 的隱式參數', '要折半的量')
M('c11-hsh', 'h', 'role-pe', '0 < ε', 'theorem half_lt_self 的顯式假設', '推出 half ε < ε')

M('c12-X', 'X', 'role-pi', 'Type', 'background variable {X : Type} [DistSpace X F]', '定義域（距離空間的點集）')
M('c12-TendsTo', 'TendsTo', 'role-builtin', '(X → F) → X → F → Prop',
  'def TendsTo (f : F → F) (a L : F) : Prop', 'ε-δ 極限的定義')
M('c12-f', 'f', 'role-pe', 'X → F', 'def TendsTo 的第一個顯式參數', '被考察的函數')
M('c12-a', 'a', 'role-pe', 'X', 'def TendsTo 的第二個顯式參數', '極限點')
M('c12-L', 'L', 'role-pe', 'F', 'def TendsTo 的第三個顯式參數', '極限值')
M('c12-F', 'F', 'role-pi', 'Type', 'background variable {F : Type} [LinearOrderedField F]', '值域（線性有序域）')
M('c12-c', 'c', 'role-pe', 'F', 'theorem lim_const (c a : F) 的第一個顯式參數', '常數值')
M('c12-ca', 'a', 'role-pe', 'F', 'theorem lim_const 的第二個顯式參數', '極限點')
M('c12-eps', 'ε', 'role-lambda', 'F', 'intro ε hε 的量化變數', '逼近精度')
M('c12-heps', 'hε', 'role-lambda', '0 < ε', 'intro ε hε 的第二個參數', 'ε 為正')
M('c12-x', 'x', 'role-lambda', 'F', 'intro x _ _ 的量化變數', '任意接近 a 的點')
M('c12-heps2', 'hε', 'role-lambda', '0 < ε', 'intro ε hε 的第二個參數', '用來與 0 比較')
M('c13-X', 'X', 'role-pi', 'Type', 'background variable {X : Type} [DistSpace X F]', '定義域（距離空間的點集）')
M('c13-f', 'f', 'role-pi', 'X → F', 'theorem lim_add {f g : X → F} 的隱式參數', '第一個函數')
M('c13-g', 'g', 'role-pi', 'F → F', 'theorem lim_add 的隱式參數', '第二個函數')
M('c13-a', 'a', 'role-pi', 'F', 'theorem lim_add {a L M : F} 的隱式參數', '共同的極限點')
M('c13-L', 'L', 'role-pi', 'F', 'theorem lim_add 的隱式參數', 'f 的極限')
M('c13-M', 'M', 'role-pi', 'F', 'theorem lim_add 的隱式參數', 'g 的極限')
M('c13-hf', 'hf', 'role-pe', 'TendsTo f a L', 'theorem lim_add 的第一個顯式假設', 'f 的極限假設')
M('c13-hg', 'hg', 'role-pe', 'TendsTo g a M', 'theorem lim_add 的第二個顯式假設', 'g 的極限假設')
M('c13-hh', 'hh', 'role-local', '0 < half ε', 'have hh 的局部事實', 'ε 的一半為正')
M('c13-d1', 'δ1', 'role-lambda', 'F', 'cases hf (half ε) hh with | intro δ1 h1 的分支綁定', 'f 的 δ')
M('c13-h1', 'h1', 'role-lambda', '0 < δ1 ∧ ∀ x, …', '分支綁定', 'f 的 δ 條件')
M('c13-d2', 'δ2', 'role-lambda', 'F', 'cases hg (half ε) hh with | intro δ2 h2 的分支綁定', 'g 的 δ')
M('c13-h2', 'h2', 'role-lambda', '0 < δ2 ∧ ∀ x, …', '分支綁定', 'g 的 δ 條件')
M('c13-x', 'x', 'role-lambda', 'F', 'intro x hx hd 的量化變數', '任意接近 a 的點')
M('c13-hx', 'hx', 'role-lambda', 'x ≠ a', 'intro x hx hd 的第二個參數', '排除 x = a')
M('c13-hd', 'hd', 'role-lambda', 'abs (x - a) < δ', 'intro x hx hd 的第三個參數', 'x 足夠接近 a')
M('c13-hd1', 'hd1', 'role-local', 'abs (x - a) < δ1', 'have hd1 的局部事實', 'x 也接近 δ1')
M('c13-hd2', 'hd2', 'role-local', 'abs (x - a) < δ2', 'have hd2 的局部事實', 'x 也接近 δ2')
M('c13-hfε', 'hfε', 'role-local', 'abs (f x - L) < half ε', 'have hfε 的局部事實', 'f 的逼近')
M('c13-hgε', 'hgε', 'role-local', 'abs (g x - M) < half ε', 'have hgε 的局部事實', 'g 的逼近')
M('c13-hsum', 'hsum', 'role-local', 'abs (f x - L) + abs (g x - M) < half ε + half ε',
  'have hsum 的局部事實', '兩項誤差之和')
M('c13-htri', 'htri', 'role-local', 'abs (f x + g x - (L + M)) ≤ abs (f x - L) + abs (g x - M)',
  'have htri 的局部事實', '三角不等式')
M('c13-htri2', 'htri', 'role-local', '同上', 'exact 前的引用', '三角不等式')

M('c14-HasDerivAt', 'HasDerivAt', 'role-builtin', '(X → F) → X → F → Prop',
  "def HasDerivAt (f : F → F) (a f' : F) : Prop", '導數的 ε-δ 定義（差商的極限）')
M('c14-f', 'f', 'role-pe', 'F → F', 'def HasDerivAt 的第一個顯式參數', '被求導的函數')
M('c14-a', 'a', 'role-pe', 'F', 'def HasDerivAt 的第二個顯式參數', '求導點')
M('c14-fp', "f'", 'role-pe', 'F', 'def HasDerivAt 的第三個顯式參數', '導數值')
M('c14-F', 'F', 'role-pi', 'Type', 'background variable', '型別參數')
M('c14-c', 'c', 'role-pe', 'F', 'theorem deriv_const (c a : F) 的第一個顯式參數', '常數值')
M('c14-ca', 'a', 'role-pe', 'F', 'theorem deriv_const 的第二個顯式參數', '求導點')
M('c14-ia', 'a', 'role-pe', 'F', 'theorem deriv_id (a : F) 的顯式參數', '求導點')
M('c14-x', 'x', 'role-pe', 'F', 'intro x hx 的量化變數', '差商中的變數')
M('c15-X', 'X', 'role-pi', 'Type', 'background variable {X : Type} [DistSpace X F]', '定義域（距離空間的點集）')
M('c15-ContinuousAt', 'ContinuousAt', 'role-builtin', '(X → F) → X → Prop',
  'def ContinuousAt (f : X → F) (a : X) : Prop', '在 a 連續的定義')
M('c15-f', 'f', 'role-pe', 'X → F', 'def ContinuousAt 的第一個顯式參數', '被考察的函數')
M('c15-a', 'a', 'role-pe', 'X', 'def ContinuousAt 的第二個顯式參數', '連續點')
M('c15-F', 'F', 'role-pi', 'Type', 'background variable {F : Type} [LinearOrderedField F]', '值域（線性有序域）')
M('c15-ContinuousOn', 'ContinuousOn', 'role-builtin', '(F → F) → F → F → Prop',
  'def ContinuousOn (f : F → F) (a b : F) : Prop', '在閉區間 [a, b] 上連續')
M('c15-f2', 'f', 'role-pe', 'F → F', 'def ContinuousOn 的第一個顯式參數', '被考察的函數')
M('c15-a2', 'a', 'role-pe', 'F', 'def ContinuousOn 的第二個顯式參數', '區間左端')
M('c15-b', 'b', 'role-pe', 'F', 'def ContinuousOn 的第三個顯式參數', '區間右端')
M('c15-c', 'c', 'role-pe', 'F', 'theorem continuousAt_const (c a : F) 的第一個顯式參數', '常數值')
M('c15-ca', 'a', 'role-pe', 'F', 'theorem continuousAt_const 的第二個顯式參數', '連續點')

M('c16-f', 'f', 'role-pi', 'Real → Real', 'theorem EVT {f : Real → Real} 的隱式參數', '連續函數')
M('c16-a', 'a', 'role-pi', 'Real', 'theorem EVT {a b : Real} 的隱式參數', '區間左端')
M('c16-b', 'b', 'role-pi', 'Real', 'theorem EVT 的隱式參數', '區間右端')
M('c16-hab', 'hab', 'role-pe', 'a ≤ b', 'theorem EVT 的第一個顯式假設', '區間非空')
M('c16-hcont', 'hcont', 'role-pe', 'ContinuousOn f a b', 'theorem EVT 的第二個顯式假設', '連續性')
M('c16-x', 'x', 'role-lambda', 'Real', '存在量化的見證者', '取到最大值的點')

M('c17-f', 'f', 'role-pi', 'Real → Real', "theorem MVT {f f' : Real → Real} 的隱式參數", '函數')
M('c17-fp', "f'", 'role-pi', 'Real → Real', 'theorem MVT 的隱式參數', '導數函數')
M('c17-a', 'a', 'role-pi', 'Real', 'theorem MVT {a b : Real} 的隱式參數', '區間左端')
M('c17-b', 'b', 'role-pi', 'Real', 'theorem MVT 的隱式參數', '區間右端')
M('c17-hab', 'hab', 'role-pe', 'a < b', 'theorem MVT 的第一個顯式假設', '區間非退化')
M('c17-hcont', 'hcont', 'role-pe', 'ContinuousOn f a b', 'theorem MVT 的第二個顯式假設', '連續性')
M('c17-hdiff', 'hdiff', 'role-pe', "∀ x, a < x → x < b → HasDerivAt f x (f' x)",
  'theorem MVT 的第三個顯式假設', '內點可微')
M('c17-c', 'c', 'role-lambda', 'Real', '存在量化的見證者', '拉格朗日中值點')

M('c18-f', 'f', 'role-pi', 'Real → Real', 'theorem IVT {f : Real → Real} 的隱式參數', '連續函數')
M('c18-a', 'a', 'role-pi', 'Real', 'theorem IVT {a b : Real} 的隱式參數', '區間左端')
M('c18-b', 'b', 'role-pi', 'Real', 'theorem IVT 的隱式參數', '區間右端')
M('c18-c', 'c', 'role-pe', 'Real', 'theorem IVT {a b c : Real} 的隱式參數', '介於兩值之間的目標值')
M('c18-hab', 'hab', 'role-pe', 'a ≤ b', 'theorem IVT 的第一個顯式假設', '區間非空')
M('c18-hcont', 'hcont', 'role-pe', 'ContinuousOn f a b', 'theorem IVT 的第二個顯式假設', '連續性')
M('c18-hfa', 'hfa', 'role-pe', 'f a ≤ c', 'theorem IVT 的第三個顯式假設', '目標值在端點值之間')
M('c18-hfc', 'hfc', 'role-pe', 'c ≤ f b', 'theorem IVT 的第四個顯式假設', '目標值在端點值之間')
M('c18-x', 'x', 'role-lambda', 'Real', '存在量化的見證者', '取到目標值的點')


# --------------------------------------------------------------- 輸出
import json
lines = ['/* ---------- 變數 metadata（Calculus.lean）---------- */',
         'window.PAGE = {', '  vars: {']
for mid, v in P.vars.items():
    lines.append('  %s: {n:%s, r:%s, t:%s, b:%s, u:%s},' % (
        json.dumps(mid, ensure_ascii=False), json.dumps(v['n'], ensure_ascii=False),
        json.dumps(v['r'], ensure_ascii=False), json.dumps(v['t'], ensure_ascii=False),
        json.dumps(v['b'], ensure_ascii=False), json.dumps(v['u'], ensure_ascii=False)))
lines += ['  }', '};']
open(os.path.join(HERE, 'calculus-vars.js'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')

# 產生 code block 對照表，供 assemble.py 使用
with open(os.path.join(HERE, 'parts', 'calc_blocks.txt'), 'w', encoding='utf-8') as f:
    for key, html in P.blocks:
        f.write('@@@%s\n%s\n' % (key, html))
print('blocks:', len(P.blocks), 'vars:', len(P.vars))
