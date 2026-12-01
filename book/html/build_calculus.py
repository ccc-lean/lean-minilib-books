#!/usr/bin/env python3
"""產生 Calculus.html 的程式碼區塊與變數 metadata（配合 assemble.py）。"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from build_pages import Page, CALC
from gen_lib import render_block, collect_defined_names

P = Page(CALC, 'Calculus.html', 'calculus-vars.js', '', '')
D = collect_defined_names(CALC)


def blk(key, start, end, markers):
    return P.code(key, start, end, markers)


# --------------------------------------------------------------- 程式碼區塊
blk('c_skel', 21, 37, [
    (22, 'Real', 1, 'c0-Real'),
    (25, 'LinearOrderedField', 1, 'c0-LOF'),
    (25, 'F', 1, 'c0-F'),
    (35, 'instLinearOrderedFieldReal', 1, 'c0-inst'),
])

blk('c_natcast', 41, 66, [
    (42, 'natCast', 1, 'c1-natCast'),
    (42, 'Nat', 1, 'c1-Nat'),
    (47, 'OfNat', 1, 'c1-OfNat'),
    (47, 'Real', 1, 'c1-Real'),
    (47, '2', 1, 'c1-two'),
    (64, 'completeness', 1, 'c1-completeness'),
    (64, 's', 1, 'c1-s'),
])

blk('c_ord', 75, 120, [
    (75, 'LT', 1, 'c2-LT'),
    (75, 'a', 1, 'c2-a'),
    (75, 'b', 1, 'c2-b'),
    (77, 'a', 1, 'c2-la'),
    (77, 'b', 1, 'c2-lb'),
    (77, 'h', 1, 'c2-lh'),
    (79, 'a', 1, 'c2-ia'),
    (79, 'h', 1, 'c2-ih'),
    (82, 'F', 1, 'c2-F'),
    (86, 'a', 1, 'c2-ra'),
    (86, 'b', 1, 'c2-rb'),
    (86, 'h', 1, 'c2-rh'),
    (86, 'c', 1, 'c2-rc'),
    (92, 'a', 1, 'c2-na'),
    (92, 'h', 1, 'c2-nh'),
    (98, 'a', 1, 'c2-ma'),
    (98, 'b', 1, 'c2-mb'),
    (98, 'c', 1, 'c2-mc'),
    (98, 'h', 1, 'c2-mh'),
    (98, 'hc', 1, 'c2-mhc'),
    (103, 'a', 1, 'c2-nna'),
    (103, 'b', 1, 'c2-nnb'),
    (103, 'ha', 1, 'c2-nnha'),
    (103, 'hb', 1, 'c2-nnhb'),
    (108, 'a', 1, 'c2-pa'),
    (108, 'b', 1, 'c2-pb'),
    (108, 'ha', 1, 'c2-pha'),
    (108, 'hb', 1, 'c2-phb'),
    (116, 'a', 1, 'c2-qa'),
    (116, 'b', 1, 'c2-qb'),
    (116, 'ha', 1, 'c2-qha'),
    (116, 'hb', 1, 'c2-qhb'),
])

blk('c_sq', 226, 268, [
    (226, 'a', 1, 'c3-a'),
    (226, 'h', 1, 'c3-h'),
    (244, 'F', 1, 'c3-F'),
    (254, 'a', 1, 'c3-sa'),
    (254, 'F', 1, 'c3-sF'),
])

blk('c_nc', 277, 374, [
    (277, 'n', 1, 'c4-n'),
    (287, 'n', 1, 'c4-pn'),
    (287, 'h', 1, 'c4-ph'),
    (302, 'm', 1, 'c4-m'),
    (302, 'n', 1, 'c4-n2'),
    (311, 'm', 1, 'c4-mm'),
    (311, 'n', 1, 'c4-nn'),
    (323, 'm', 1, 'c4-km'),
    (323, 'n', 1, 'c4-kn'),
    (323, 'h', 1, 'c4-kh'),
    (353, 'm', 1, 'c4-im'),
    (353, 'n', 1, 'c4-in'),
    (353, 'h', 1, 'c4-ih'),
    (362, 'natCast', 1, 'c4-one'),
    (368, 'natCast', 1, 'c4-pair'),
])

blk('c_arch', 385, 456, [
    (385, 'x', 1, 'c5-x'),
    (389, 'h0', 1, 'c5-h0'),
    (390, 'completeness', 1, 'c5-comp'),
    (398, 'L', 1, 'c5-L'),
    (400, 'hL', 1, 'c5-hL'),
    (405, 'h1', 1, 'c5-h1'),
    (408, 'hLt', 1, 'c5-hLt'),
    (417, 'hnotub', 1, 'c5-hnotub'),
    (419, 'hex', 1, 'c5-hex'),
    (421, 'y', 1, 'c5-y'),
    (422, 'hyS', 1, 'c5-hyS'),
    (423, 'hny', 1, 'c5-hny'),
    (432, 'n', 1, 'c5-n'),
    (433, 'hup', 1, 'c5-hup'),
    (446, 'em', 1, 'c5-em'),
    (447, "heq'", 1, 'c5-heq'),
    (449, 'hx', 1, 'c5-hx'),
    (453, 'lt_add_one', 1, 'c5-lao'),
])

blk('c_sup', 467, 501, [
    (467, 'a', 1, 'c6-a'),
    (467, 'ε', 1, 'c6-eps'),
    (467, 'hε', 1, 'c6-heps'),
    (485, 's', 1, 'c6-s'),
    (485, 'L', 1, 'c6-L'),
    (485, 'ε', 1, 'c6-eps2'),
    (485, 'hε', 1, 'c6-heps2'),
    (487, 'hL', 1, 'c6-hL'),
    (489, 'hcon', 1, 'c6-hcon'),
    (490, 'hub', 1, 'c6-hub'),
    (499, 'hcon2', 1, 'c6-hcon2'),
    (500, 'sub_lt_self', 1, 'c6-sls'),
])

blk('c_sqrt', 570, 605, [
    (570, 'Real', 1, 'c7-Real'),
    (575, 'Real', 1, 'c7-R2'),
    (580, 'a', 1, 'c7-a'),
    (591, 'y', 1, 'c7-y'),
    (591, 'h', 1, 'c7-h'),
    (602, 'sqrtTwoSet', 1, 'c7-set'),
])

blk('c_sqrt2', 605, 640, [
    (605, 'L', 1, 'c8-L'),
    (605, 'sq', 1, 'c8-sq'),
    (606, 'h0S', 1, 'c8-h0S'),
    (607, 'sq', 1, 'c8-sq2'),
    (612, 'hSne', 1, 'c8-hSne'),
    (613, 'hSbd', 1, 'c8-hSbd'),
    (615, 'y', 1, 'c8-y'),
    (615, 'hy', 1, 'c8-hy'),
    (623, 'completeness', 1, 'c8-comp'),
    (623, 'sqrtTwoSet', 1, 'c8-set'),
    (624, 'L', 1, 'c8-L2'),
    (624, 'hL', 1, 'c8-hL'),
])

blk('c_abs', 797, 880, [
    (797, 'abs', 1, 'c9-abs'),
    (797, 'x', 1, 'c9-x'),
    (797, 'F', 1, 'c9-F'),
    (813, 'x', 1, 'c9-onx'),
    (813, 'h', 1, 'c9-onh'),
    (818, 'x', 1, 'c9-opx'),
    (818, 'h', 1, 'c9-oph'),
    (827, 'x', 1, 'c9-anx'),
    (841, 'x', 1, 'c9-nnx'),
    (847, 'x', 1, 'c9-lax'),
    (855, 'x', 1, 'c9-nlx'),
    (863, 'x', 1, 'c9-alx'),
    (863, 'y', 1, 'c9-aly'),
])

blk('c_tri', 882, 892, [
    (882, 'a', 1, 'c10-a'),
    (882, 'b', 1, 'c10-b'),
    (882, 'F', 1, 'c10-F'),
])

blk('c_mm', 967, 1058, [
    (967, 'min', 1, 'c11-min'),
    (967, 'a', 1, 'c11-a'),
    (967, 'b', 1, 'c11-b'),
    (967, 'F', 1, 'c11-F'),
    (970, 'a', 1, 'c11-mla'),
    (970, 'b', 1, 'c11-mlb'),
    (981, 'a', 1, 'c11-mra'),
    (981, 'b', 1, 'c11-mrb'),
    (988, 'a', 1, 'c11-lta'),
    (988, 'b', 1, 'c11-ltb'),
    (988, 'c', 1, 'c11-ltc'),
    (988, 'hb', 1, 'c11-lthb'),
    (988, 'hc', 1, 'c11-lthc'),
    (995, 'max', 1, 'c11-max'),
    (998, 'a', 1, 'c11-mxa'),
    (998, 'b', 1, 'c11-mxb'),
    (1027, 'half', 1, 'c11-half'),
    (1027, 'ε', 1, 'c11-heps'),
    (1030, 'ε', 1, 'c11-hpeps'),
    (1030, 'h', 1, 'c11-hph'),
    (1035, 'ε', 1, 'c11-haeps'),
    (1053, 'ε', 1, 'c11-hseps'),
    (1053, 'h', 1, 'c11-hsh'),
])

blk('c_lim', 1063, 1073, [
    (1063, 'TendsTo', 1, 'c12-TendsTo'),
    (1063, 'f', 1, 'c12-f'),
    (1063, 'a', 1, 'c12-a'),
    (1063, 'L', 1, 'c12-L'),
    (1063, 'F', 1, 'c12-F'),
    (1067, 'c', 1, 'c12-c'),
    (1067, 'a', 1, 'c12-ca'),
    (1068, 'ε', 1, 'c12-eps'),
    (1068, 'hε', 1, 'c12-heps'),
    (1070, 'x', 1, 'c12-x'),
    (1073, 'hε', 1, 'c12-heps2'),
])

blk('c_limadd', 1076, 1098, [
    (1076, 'f', 1, 'c13-f'),
    (1076, 'g', 1, 'c13-g'),
    (1076, 'a', 1, 'c13-a'),
    (1076, 'L', 1, 'c13-L'),
    (1076, 'M', 1, 'c13-M'),
    (1077, 'hf', 1, 'c13-hf'),
    (1077, 'hg', 1, 'c13-hg'),
    (1080, 'hh', 1, 'c13-hh'),
    (1082, 'δ1', 1, 'c13-d1'),
    (1082, 'h1', 1, 'c13-h1'),
    (1084, 'δ2', 1, 'c13-d2'),
    (1084, 'h2', 1, 'c13-h2'),
    (1086, 'x', 1, 'c13-x'),
    (1086, 'hx', 1, 'c13-hx'),
    (1086, 'hd', 1, 'c13-hd'),
    (1087, 'hd1', 1, 'c13-hd1'),
    (1088, 'hd2', 1, 'c13-hd2'),
    (1089, 'hfε', 1, 'c13-hfε'),
    (1090, 'hgε', 1, 'c13-hgε'),
    (1091, 'hsum', 1, 'c13-hsum'),
    (1094, 'htri', 1, 'c13-htri'),
    (1098, 'htri', 1, 'c13-htri2'),
])

blk('c_deriv', 1329, 1346, [
    (1329, 'HasDerivAt', 1, 'c14-HasDerivAt'),
    (1329, 'f', 1, 'c14-f'),
    (1329, 'a', 1, 'c14-a'),
    (1329, "f'", 1, 'c14-fp'),
    (1329, 'F', 1, 'c14-F'),
    (1333, 'c', 1, 'c14-c'),
    (1333, 'a', 1, 'c14-ca'),
    (1340, 'a', 1, 'c14-ia'),
    (1343, 'x', 1, 'c14-x'),
])

blk('c_cont', 1596, 1610, [
    (1596, 'ContinuousAt', 1, 'c15-ContinuousAt'),
    (1596, 'f', 1, 'c15-f'),
    (1596, 'a', 1, 'c15-a'),
    (1596, 'F', 1, 'c15-F'),
    (1600, 'ContinuousOn', 1, 'c15-ContinuousOn'),
    (1600, 'f', 1, 'c15-f2'),
    (1600, 'a', 1, 'c15-a2'),
    (1600, 'b', 1, 'c15-b'),
    (1604, 'c', 1, 'c15-c'),
    (1604, 'a', 1, 'c15-ca'),
])

blk('c_evt', 1845, 1850, [
    (1845, 'f', 1, 'c16-f'),
    (1845, 'a', 1, 'c16-a'),
    (1845, 'b', 1, 'c16-b'),
    (1846, 'hab', 1, 'c16-hab'),
    (1846, 'hcont', 1, 'c16-hcont'),
    (1847, 'x', 1, 'c16-x'),
])

blk('c_mvt', 2158, 2163, [
    (2158, 'f', 1, 'c17-f'),
    (2158, "f'", 1, 'c17-fp'),
    (2158, 'a', 1, 'c17-a'),
    (2158, 'b', 1, 'c17-b'),
    (2159, 'hab', 1, 'c17-hab'),
    (2159, 'hcont', 1, 'c17-hcont'),
    (2160, 'hdiff', 1, 'c17-hdiff'),
    (2161, 'c', 1, 'c17-c'),
])

blk('c_ivt', 2203, 2208, [
    (2203, 'f', 1, 'c18-f'),
    (2203, 'a', 1, 'c18-a'),
    (2203, 'b', 1, 'c18-b'),
    (2203, 'c', 1, 'c18-c'),
    (2204, 'hab', 1, 'c18-hab'),
    (2204, 'hcont', 1, 'c18-hcont'),
    (2205, 'hfa', 1, 'c18-hfa'),
    (2205, 'hfc', 1, 'c18-hfc'),
    (2206, 'x', 1, 'c18-x'),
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

M('c12-TendsTo', 'TendsTo', 'role-builtin', '(F → F) → F → F → Prop',
  'def TendsTo (f : F → F) (a L : F) : Prop', 'ε-δ 極限的定義')
M('c12-f', 'f', 'role-pe', 'F → F', 'def TendsTo 的第一個顯式參數', '被考察的函數')
M('c12-a', 'a', 'role-pe', 'F', 'def TendsTo 的第二個顯式參數', '極限點')
M('c12-L', 'L', 'role-pe', 'F', 'def TendsTo 的第三個顯式參數', '極限值')
M('c12-F', 'F', 'role-pi', 'Type', 'background variable', '型別參數')
M('c12-c', 'c', 'role-pe', 'F', 'theorem lim_const (c a : F) 的第一個顯式參數', '常數值')
M('c12-ca', 'a', 'role-pe', 'F', 'theorem lim_const 的第二個顯式參數', '極限點')
M('c12-eps', 'ε', 'role-lambda', 'F', 'intro ε hε 的量化變數', '逼近精度')
M('c12-heps', 'hε', 'role-lambda', '0 < ε', 'intro ε hε 的第二個參數', 'ε 為正')
M('c12-x', 'x', 'role-lambda', 'F', 'intro x _ _ 的量化變數', '任意接近 a 的點')
M('c12-heps2', 'hε', 'role-lambda', '0 < ε', 'intro ε hε 的第二個參數', '用來與 0 比較')

M('c13-f', 'f', 'role-pi', 'F → F', 'theorem lim_add {f g : F → F} 的隱式參數', '第一個函數')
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

M('c14-HasDerivAt', 'HasDerivAt', 'role-builtin', '(F → F) → F → F → Prop',
  "def HasDerivAt (f : F → F) (a f' : F) : Prop", '導數的 ε-δ 定義（差商的極限）')
M('c14-f', 'f', 'role-pe', 'F → F', 'def HasDerivAt 的第一個顯式參數', '被求導的函數')
M('c14-a', 'a', 'role-pe', 'F', 'def HasDerivAt 的第二個顯式參數', '求導點')
M('c14-fp', "f'", 'role-pe', 'F', 'def HasDerivAt 的第三個顯式參數', '導數值')
M('c14-F', 'F', 'role-pi', 'Type', 'background variable', '型別參數')
M('c14-c', 'c', 'role-pe', 'F', 'theorem deriv_const (c a : F) 的第一個顯式參數', '常數值')
M('c14-ca', 'a', 'role-pe', 'F', 'theorem deriv_const 的第二個顯式參數', '求導點')
M('c14-ia', 'a', 'role-pe', 'F', 'theorem deriv_id (a : F) 的顯式參數', '求導點')
M('c14-x', 'x', 'role-pe', 'F', 'intro x hx 的量化變數', '差商中的變數')

M('c15-ContinuousAt', 'ContinuousAt', 'role-builtin', '(F → F) → F → Prop',
  'def ContinuousAt (f : F → F) (a : F) : Prop', '在 a 連續的定義')
M('c15-f', 'f', 'role-pe', 'F → F', 'def ContinuousAt 的第一個顯式參數', '被考察的函數')
M('c15-a', 'a', 'role-pe', 'F', 'def ContinuousAt 的第二個顯式參數', '連續點')
M('c15-F', 'F', 'role-pi', 'Type', 'background variable', '型別參數')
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
