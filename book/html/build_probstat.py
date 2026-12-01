#!/usr/bin/env python3
"""產生 ProbStat.html 的程式碼區塊與變數 metadata（配合 assemble.py）。"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from build_pages import Page, PROB
from gen_lib import collect_defined_names

P = Page(PROB, 'ProbStat.html', 'probstat-vars.js', '', '')
D = collect_defined_names(PROB)


def blk(key, start, end, markers):
    return P.code(key, start, end, markers)


M = lambda mid, *t: P.var(mid, *t)

# --------------------------------------------------------------- 程式碼區塊
blk('p_skel', 23, 32, [
    (24, 'Disjoint', 1, 'p0-Disjoint'),
    (24, 's', 1, 'p0-s'),
    (24, 't', 1, 'p0-t'),
    (27, 'ProbSpace', 1, 'p0-ProbSpace'),
    (27, 'Ω', 1, 'p0-Ω'),
    (28, 'P', 1, 'p0-P'),
    (29, 'p_nonneg', 1, 'p0-nonneg'),
    (30, 'p_empty', 1, 'p0-empty'),
    (31, 'p_full', 1, 'p0-full'),
    (32, 'p_add', 1, 'p0-add'),
])

blk('p_compl', 42, 55, [
    (43, 's', 1, 'p1-s'),
    (43, 'p_add_compl', 1, 'p1-theorem'),
    (44, 'hd', 1, 'p1-hd'),
    (45, 'a', 1, 'p1-a'),
    (45, 'hpair', 1, 'p1-hpair'),
    (50, 's', 1, 'p1-s2'),
    (50, 'p_compl', 1, 'p1-theorem2'),
    (51, 'compl', 1, 'p1-compl'),
    (54, 'p_add_compl', 1, 'p1-ref'),
])

blk('p_mono', 57, 73, [
    (58, 's', 1, 'p2-s'),
    (58, 'p_le_one', 1, 'p2-theorem'),
    (59, 'h1', 1, 'p2-h1'),
    (64, 's', 1, 'p2-s2'),
    (64, 't', 1, 'p2-t'),
    (64, 'hsub', 1, 'p2-hsub'),
    (64, 'p_mono', 1, 'p2-theorem2'),
    (65, 'hsplit', 1, 'p2-hsplit'),
    (66, 'hdisj', 1, 'p2-hdisj'),
    (67, 'a', 1, 'p2-a'),
    (67, 'hpair', 1, 'p2-hpair'),
    (68, 'hp', 1, 'p2-hp'),
    (70, 'h1', 1, 'p2-h1b'),
    (72, 'h2', 1, 'p2-h2'),
])

blk('p_union', 75, 119, [
    (76, 's', 1, 'p3-s'),
    (76, 't', 1, 'p3-t'),
    (76, 'p_union', 1, 'p3-theorem'),
    (77, 'hsplit', 1, 'p3-hsplit'),
    (78, 'a', 1, 'p3-a'),
    (84, 'em', 1, 'p3-em'),
    (85, 'hs', 1, 'p3-hs'),
    (86, 'hns', 1, 'p3-hns'),
    (91, 'hdisj1', 1, 'p3-hdisj1'),
    (95, 'h1', 1, 'p3-h1'),
    (98, 'hsplit2', 1, 'p3-hsplit2'),
    (109, 'hdisj2', 1, 'p3-hdisj2'),
    (114, 'h2', 1, 'p3-h2'),
    (118, 'h3', 1, 'p3-h3'),
])

blk('p_cond', 140, 164, [
    (141, 'p_cond', 1, 'p4-cond'),
    (141, 's', 1, 'p4-s'),
    (141, 't', 1, 'p4-t'),
    (141, '_ht', 1, 'p4-ht'),
    (142, 'P', 1, 'p4-P'),
    (145, 'p_cond_le_one', 1, 'p4-theorem'),
    (145, 'ht', 1, 'p4-ht2'),
    (147, 'hpt', 1, 'p4-hpt'),
    (148, 'h1', 1, 'p4-h1'),
    (150, 'mul_inv_cancel', 1, 'p4-mic'),
    (154, 'p_cond_self', 1, 'p4-theorem2'),
    (154, 'hs', 1, 'p4-hs'),
    (160, 'bayes', 1, 'p4-theorem3'),
    (160, 'hs', 1, 'p4-hs2'),
    (160, 'ht', 1, 'p4-ht3'),
    (163, 'inter_comm', 1, 'p4-ic'),
])

blk('p_total', 166, 194, [
    (168, 'p_total', 1, 'p5-theorem'),
    (168, 's', 1, 'p5-s'),
    (168, 't₁', 1, 'p5-t1'),
    (168, 't₂', 1, 'p5-t2'),
    (168, 'hcov', 1, 'p5-hcov'),
    (168, 'hdisj', 1, 'p5-hdisj'),
    (170, 'hsplit', 1, 'p5-hsplit'),
    (172, 'hd', 1, 'p5-hd'),
    (173, 'a', 1, 'p5-a'),
    (173, 'hpair', 1, 'p5-hpair'),
    (174, 'h1', 1, 'p5-h1'),
    (175, 'h2', 1, 'p5-h2'),
    (184, 'p_cond_add', 1, 'p5-theorem2'),
    (184, 's₁', 1, 'p5-s1'),
    (184, 's₂', 1, 'p5-s2'),
    (184, 'h', 1, 'p5-h'),
    (188, 'hsplit', 1, 'p5-hsplit2'),
    (189, 'hd', 1, 'p5-hd2'),
])

blk('p_diff', 196, 216, [
    (197, 's', 1, 'p6-s'),
    (197, 't', 1, 'p6-t'),
    (197, 'p_diff', 1, 'p6-theorem'),
    (198, 'hsplit', 1, 'p6-hsplit'),
    (199, 'a', 1, 'p6-a'),
    (209, 'hdisj', 1, 'p6-hdisj'),
    (214, 'hp', 1, 'p6-hp'),
])

blk('p_uniform', 229, 297, [
    (230, 'setFilter', 1, 'p7-setFilter'),
    (230, 's', 1, 'p7-s'),
    (232, 'x', 1, 'p7-x'),
    (232, 'xs', 1, 'p7-xs'),
    (239, 'setFilter_empty', 1, 'p7-theorem'),
    (248, 'length_setFilter_univ', 1, 'p7-theorem2'),
    (248, 'xs', 1, 'p7-xs2'),
    (257, 'length_setFilter_union', 1, 'p7-theorem3'),
    (257, 'hd', 1, 'p7-hd'),
    (257, 's', 1, 'p7-s2'),
    (257, 't', 1, 'p7-t'),
    (265, 'hs', 1, 'p7-hs'),
    (266, 'htn', 1, 'p7-htn'),
    (270, 'ht', 1, 'p7-ht'),
    (277, 'list_length_pos', 1, 'p7-theorem4'),
    (283, 'uniform', 1, 'p7-uniform'),
    (283, 'xs', 1, 'p7-xs3'),
    (286, 'uniform_empty', 1, 'p7-theorem5'),
    (292, 'uniform_full', 1, 'p7-theorem6'),
    (292, 'hne', 1, 'p7-hne'),
    (296, 'hpos', 1, 'p7-hpos'),
])

blk('p_model', 299, 349, [
    (300, 'setFilter_ne_nil_of_mem', 1, 'p8-theorem'),
    (301, 'h', 1, 'p8-h'),
    (324, 'uniform_pos', 1, 'p8-theorem2'),
    (324, 'hne', 1, 'p8-hne'),
    (324, 's', 1, 'p8-s'),
    (325, 'h', 1, 'p8-h2'),
    (327, 'h1', 1, 'p8-h1'),
    (329, 'h2', 1, 'p8-h2b'),
    (335, 'uniformProbSpace', 1, 'p8-model'),
    (335, 'xs', 1, 'p8-xs'),
    (335, 'hne', 1, 'p8-hne2'),
    (337, 'P', 1, 'p8-P'),
    (338, 'p_nonneg', 1, 'p8-nonneg'),
    (342, 'p_empty', 1, 'p8-empty'),
    (343, 'p_full', 1, 'p8-full'),
    (344, 'p_add', 1, 'p8-add'),
    (345, 's', 1, 'p8-s2'),
    (345, 't', 1, 'p8-t'),
    (345, 'hd', 1, 'p8-hd'),
])

blk('p_indep', 361, 401, [
    (362, 'Independent', 1, 'p9-Independent'),
    (362, 's', 1, 'p9-s'),
    (362, 't', 1, 'p9-t'),
    (365, 'independent_symm', 1, 'p9-theorem'),
    (365, 'h', 1, 'p9-h'),
    (370, 'independent_compl_left', 1, 'p9-theorem2'),
    (370, 'h', 1, 'p9-h2'),
    (373, 'h1', 1, 'p9-h1'),
    (378, 'p_diff', 1, 'p9-pdiff'),
    (383, 'independent_compl_right', 1, 'p9-theorem3'),
    (386, 'p_diff', 1, 'p9-pdiff2'),
    (390, 'independent_iff_cond', 1, 'p9-theorem4'),
    (390, 'ht', 1, 'p9-ht'),
    (394, 'h', 1, 'p9-h3'),
    (398, 'h', 1, 'p9-h4'),
    (399, 'h1', 1, 'p9-h1b'),
])

blk('p_listsum', 411, 512, [
    (412, 'listSum', 1, 'p10-listSum'),
    (414, 'x', 1, 'p10-x'),
    (414, 'xs', 1, 'p10-xs'),
    (417, 'listSum_append', 1, 'p10-theorem'),
    (417, 'xs', 1, 'p10-xs2'),
    (417, 'ys', 1, 'p10-ys'),
    (427, 'listSum_nonneg', 1, 'p10-theorem2'),
    (427, 'h', 1, 'p10-h'),
    (434, 'listSum_map_id', 1, 'p10-theorem3'),
    (442, 'listSum_congr', 1, 'p10-theorem4'),
    (442, 'f', 1, 'p10-f'),
    (442, 'g', 1, 'p10-g'),
    (443, 'h', 1, 'p10-h2'),
    (451, 'listSum_add_map', 1, 'p10-theorem5'),
    (451, 'f', 1, 'p10-f2'),
    (451, 'g', 1, 'p10-g2'),
    (462, 'listSum_map_mul_right', 1, 'p10-theorem6'),
    (462, 'c', 1, 'p10-c'),
    (471, 'listSum_map_mul_neg_left', 1, 'p10-theorem7'),
    (481, 'listSum_map_mul_neg_right', 1, 'p10-theorem8'),
    (490, 'listSum_mono', 1, 'p10-theorem9'),
    (500, 'listSum_eq_zero', 1, 'p10-theorem10'),
    (500, 'h', 1, 'p10-h3'),
    (501, 'hz', 1, 'p10-hz'),
])

blk('p_mean', 515, 533, [
    (516, 'mean', 1, 'p11-mean'),
    (516, 'xs', 1, 'p11-xs'),
    (520, 'mean_nonneg', 1, 'p11-theorem'),
    (520, 'hne', 1, 'p11-hne'),
    (520, 'h', 1, 'p11-h'),
    (527, 'mean_mono', 1, 'p11-theorem2'),
    (527, 'hne', 1, 'p11-hne2'),
    (527, 'f', 1, 'p11-f'),
    (527, 'g', 1, 'p11-g'),
    (528, 'h', 1, 'p11-h2'),
])

blk('p_var', 535, 576, [
    (536, 'variance', 1, 'p12-variance'),
    (536, 'xs', 1, 'p12-xs'),
    (540, 'listSum_map_const', 1, 'p12-theorem'),
    (540, 'c', 1, 'p12-c'),
    (550, 'mean_map_const', 1, 'p12-theorem2'),
    (550, 'hne', 1, 'p12-hne'),
    (550, 'c', 1, 'p12-c2'),
    (560, 'variance_nonneg', 1, 'p12-theorem3'),
    (560, 'xs', 1, 'p12-xs2'),
    (561, 'mean', 1, 'p12-mean'),
    (571, 'x', 1, 'p12-x'),
    (571, 'xs', 1, 'p12-xs3'),
])

blk('p_varcalc', 578, 646, [
    (579, 'mean_congr', 1, 'p13-theorem'),
    (579, '_hne', 1, 'p13-hne'),
    (579, 'f', 1, 'p13-f'),
    (579, 'g', 1, 'p13-g'),
    (580, 'h', 1, 'p13-h'),
    (586, 'mean_add_map', 1, 'p13-theorem2'),
    (586, 'f', 1, 'p13-f2'),
    (586, 'g', 1, 'p13-g2'),
    (596, 'mean_neg_map', 1, 'p13-theorem3'),
    (596, 'f', 1, 'p13-f3'),
    (608, 'variance_eq', 1, 'p13-theorem4'),
    (608, 'xs', 1, 'p13-xs'),
    (608, 'hne', 1, 'p13-hne2'),
    (613, 'e1', 1, 'p13-e1'),
    (617, 'e2', 1, 'p13-e2'),
    (626, 'e3', 1, 'p13-e3'),
    (632, 'e4', 1, 'p13-e4'),
    (640, 'e5', 1, 'p13-e5'),
])

blk('p_nary', 658, 707, [
    (659, 'PairwiseDisjoint', 1, 'p14-PairwiseDisjoint'),
    (661, 'Disjoint', 1, 'p14-Disjoint'),
    (664, 'mem_foldr_union', 1, 'p14-theorem'),
    (664, 'a', 1, 'p14-a'),
    (664, 'ts', 1, 'p14-ts'),
    (665, 'h', 1, 'p14-h'),
    (679, 'p_total_list', 1, 'p14-theorem2'),
    (679, 's', 1, 'p14-s'),
    (679, 'ts', 1, 'p14-ts2'),
    (679, 'hdisj', 1, 'p14-hdisj'),
    (680, 'listSum', 1, 'p14-listSum'),
    (687, 'hdisj2', 1, 'p14-hdisj2'),
    (688, 'hd', 1, 'p14-hd'),
    (702, 'p_total_list_univ', 1, 'p14-theorem3'),
    (703, 'hcov', 1, 'p14-hcov'),
    (705, 'h1', 1, 'p14-h1'),
])

blk('p_exp', 719, 782, [
    (720, 'listSum_filter_le', 1, 'p15-theorem'),
    (720, 's', 1, 'p15-s'),
    (720, 'xs', 1, 'p15-xs'),
    (720, 'f', 1, 'p15-f'),
    (721, 'hpos', 1, 'p15-hpos'),
    (738, 'mem_setFilter_iff', 1, 'p15-theorem2'),
    (738, 'x', 1, 'p15-x'),
    (739, 'h', 1, 'p15-h'),
    (757, 'listSum_ge_mul_const', 1, 'p15-theorem3'),
    (757, 'c', 1, 'p15-c'),
    (758, 'h', 1, 'p15-h2'),
    (770, 'le_div_iff_mul_le', 1, 'p15-theorem4'),
    (770, 'hc', 1, 'p15-hc'),
])

blk('p_markov', 784, 825, [
    (785, 'expectation', 1, 'p16-expectation'),
    (785, 'xs', 1, 'p16-xs'),
    (785, 'f', 1, 'p16-f'),
    (790, 'markov', 1, 'p16-theorem'),
    (790, 'xs', 1, 'p16-xs2'),
    (790, 'hne', 1, 'p16-hne'),
    (790, 'f', 1, 'p16-f2'),
    (791, 'hpos', 1, 'p16-hpos'),
    (791, 'c', 1, 'p16-c'),
    (791, 'hc', 1, 'p16-hc'),
    (793, 'hexp', 1, 'p16-hexp'),
    (799, 'huniform', 1, 'p16-huniform'),
    (802, 'h1', 1, 'p16-h1'),
    (807, 'hcount', 1, 'p16-hcount'),
    (816, 'hall', 1, 'p16-hall'),
])

blk('p_cheb', 834, 858, [
    (835, 'mean_add_const', 1, 'p17-theorem'),
    (835, 'xs', 1, 'p17-xs'),
    (835, 'hne', 1, 'p17-hne'),
    (835, 'c', 1, 'p17-c'),
    (837, 'hexp', 1, 'p17-hexp'),
    (843, "hne'", 1, 'p17-hne2'),
    (855, 'chebyshev', 1, 'p17-theorem2'),
    (855, 'xs', 1, 'p17-xs2'),
    (855, 'hne', 1, 'p17-hne3'),
    (855, 'c', 1, 'p17-c2'),
    (855, 'hc', 1, 'p17-hc'),
    (856, 'variance', 1, 'p17-variance'),
    (857, 'markov', 1, 'p17-markov'),
    (858, 'sq_nonneg', 1, 'p17-sq'),
])

# --------------------------------------------------------------- 變數 metadata
M('p0-Disjoint', 'Disjoint', 'role-builtin', 'Set α → Set α → Prop',
  'def Set.Disjoint {α : Type} (s t : Set α) : Prop', '兩集合不相交')
M('p0-s', 's', 'role-pe', 'Set α', 'def Set.Disjoint 的第一個顯式參數', '被比較的集合之一')
M('p0-t', 't', 'role-pe', 'Set α', 'def Set.Disjoint 的第二個顯式參數', '被比較的集合之一')
M('p0-ProbSpace', 'ProbSpace', 'role-builtin', 'Type → Type',
  'class ProbSpace (Ω : Type)', '機率空間的類別')
M('p0-Ω', 'Ω', 'role-pe', 'Type', 'class ProbSpace 的參數', '樣本空間')
M('p0-P', 'P', 'role-builtin', 'Set Ω → Real', 'class ProbSpace 的欄位 P', '機率測度')
M('p0-nonneg', 'p_nonneg', 'role-builtin', '∀ s, 0 ≤ P s', 'class ProbSpace 的欄位 p_nonneg', '機率非負')
M('p0-empty', 'p_empty', 'role-builtin', 'P ∅ = 0', 'class ProbSpace 的欄位 p_empty', '空集機率為零')
M('p0-full', 'p_full', 'role-builtin', 'P univ = 1', 'class ProbSpace 的欄位 p_full', '全集機率為一')
M('p0-add', 'p_add', 'role-builtin', '∀ s t, Disjoint s t → P s + P t = P (s ∪ t)',
  'class ProbSpace 的欄位 p_add', '有限可加性')

M('p1-s', 's', 'role-pe', 'Set Ω', 'theorem p_add_compl (s : Set Ω) 的顯式參數', '待測的事件')
M('p1-theorem', 'p_add_compl', 'role-builtin', 'P s + P (compl s) = 1',
  'theorem p_add_compl', '全集分解')
M('p1-hd', 'hd', 'role-local', 'Disjoint s (compl s)', 'have hd 的局部事實', '事件與其補集不相交')
M('p1-a', 'a', 'role-lambda', 'Ω', 'intro a hpair 的量化變數', '任意樣本點')
M('p1-hpair', 'hpair', 'role-lambda', 'a ∈ s ∧ a ∈ compl s', 'intro a hpair 的第二個參數',
  '矛盾：a 同時在 s 與其補集')
M('p1-s2', 's', 'role-pe', 'Set Ω', 'theorem p_compl (s : Set Ω) 的顯式參數', '待取補集的事件')
M('p1-theorem2', 'p_compl', 'role-builtin', 'P (compl s) = 1 - P s', 'theorem p_compl', '補集公式')
M('p1-compl', 'compl', 'role-builtin', 'Set α → Set α', 'calc 中的 compl s', '補集')
M('p1-ref', 'p_add_compl', 'role-builtin', 'P s + P (compl s) = 1',
  'rw [p_add_compl] 的引用', '把 P s + P (compl s) 換成 1')

M('p2-s', 's', 'role-pe', 'Set Ω', 'theorem p_le_one (s : Set Ω) 的顯式參數', '任一事件')
M('p2-theorem', 'p_le_one', 'role-builtin', 'P s ≤ 1', 'theorem p_le_one', '機率不超過一')
M('p2-h1', 'h1', 'role-local', 'P s ≤ P s + P (compl s)', 'have h1 的局部事實', '加上非負項不會變小')
M('p2-s2', 's', 'role-pe', 'Set Ω', 'theorem p_mono {s t : Set Ω} 的隱式參數', '子事件')
M('p2-t', 't', 'role-pe', 'Set Ω', 'theorem p_mono 的隱式參數', '父事件')
M('p2-hsub', 'hsub', 'role-pe', 's ⊆ t', 'theorem p_mono 的顯式假設', '子事件包含關係')
M('p2-theorem2', 'p_mono', 'role-builtin', 's ⊆ t → P s ≤ P t', 'theorem p_mono', '機率的單調性')
M('p2-hsplit', 'hsplit', 'role-local', 't = s ∪ (t \\ s)', 'have hsplit 的局部事實', '把父事件拆成兩塊')
M('p2-hdisj', 'hdisj', 'role-local', 'Set.Disjoint s (t \\ s)', 'have hdisj 的局部事實', '兩塊不相交')
M('p2-a', 'a', 'role-lambda', 'Ω', 'intro a hpair 的量化變數', '任意樣本點')
M('p2-hpair', 'hpair', 'role-lambda', 'a ∈ s ∧ a ∈ t \\ s', 'intro a hpair 的第二個參數', '矛盾前提')
M('p2-hp', 'hp', 'role-local', 'a ∈ t ∧ ¬ a ∈ s', 'have hp 的局部事實', '推出矛盾')
M('p2-h1b', 'h1', 'role-local', 'P s + P (t \\ s) = P t', 'have h1 := p_add … 的局部事實', '可加性給出拆分式')
M('p2-h2', 'h2', 'role-local', 'P s ≤ P s + P (t \\ s)', 'have h2 的局部事實', '右端非負')

M('p3-s', 's', 'role-pe', 'Set Ω', 'theorem p_union (s t : Set Ω) 的第一個顯式參數', '左事件')
M('p3-t', 't', 'role-pe', 'Set Ω', 'theorem p_union 的第二個顯式參數', '右事件')
M('p3-theorem', 'p_union', 'role-builtin', 'P (s ∪ t) = P s + P t - P (s ∩ t)',
  'theorem p_union', '容斥公式')
M('p3-hsplit', 'hsplit', 'role-local', 's ∪ t = s ∪ (t \\ s)', 'have hsplit 的局部事實', '拆出差集')
M('p3-a', 'a', 'role-lambda', 'Ω', 'refine Set.ext fun a => ?_ 的量化變數', '任意樣本點')
M('p3-em', 'em', 'role-builtin', 'axiom em', 'cases em (a ∈ s)', '排中律')
M('p3-hs', 'hs', 'role-case', 'a ∈ s', 'cases em 的 inl 分支綁定', 'a 在 s 裡')
M('p3-hns', 'hns', 'role-case', '¬ a ∈ s', 'cases em 的 inr 分支綁定', 'a 不在 s 裡')
M('p3-hdisj1', 'hdisj1', 'role-local', 'Set.Disjoint s (t \\ s)', 'have hdisj1 的局部事實', '拆出的兩塊不相交')
M('p3-h1', 'h1', 'role-local', 'P (s ∪ t) = P s + P (t \\ s)', 'have h1 的局部事實', '第一步拆分')
M('p3-hsplit2', 'hsplit2', 'role-local', 't = (s ∩ t) ∪ (t \\ s)', 'have hsplit2 的局部事實', '拆出交集')
M('p3-hdisj2', 'hdisj2', 'role-local', 'Set.Disjoint (s ∩ t) (t \\ s)',
  'have hdisj2 的局部事實', '交集與差集不相交')
M('p3-h2', 'h2', 'role-local', 'P t = P (s ∩ t) + P (t \\ s)', 'have h2 的局部事實', '第二步拆分')
M('p3-h3', 'h3', 'role-local', 'P (t \\ s) = P t - P (s ∩ t)', 'have h3 的局部事實', '差集用減法表示')

M('p4-cond', 'p_cond', 'role-builtin', 'Set Ω → Set Ω → (P t ≠ 0) → Real',
  'noncomputable def p_cond (s t : Set Ω) (_ht : P t ≠ 0) : Real', '條件機率')
M('p4-s', 's', 'role-pe', 'Set Ω', 'def p_cond 的第一個顯式參數', '條件事件')
M('p4-t', 't', 'role-pe', 'Set Ω', 'def p_cond 的第二個顯式參數', '被條件化的事件')
M('p4-ht', '_ht', 'role-pe', 'P t ≠ 0', 'def p_cond 的第三個顯式參數', '分母不為零')
M('p4-P', 'P', 'role-builtin', 'Set Ω → Real', 'class ProbSpace 的欄位 P', '機率測度')
M('p4-theorem', 'p_cond_le_one', 'role-builtin', 'p_cond s t ht ≤ 1', 'theorem p_cond_le_one',
  '條件機率不超過一')
M('p4-ht2', 'ht', 'role-pe', 'P t ≠ 0', 'theorem p_cond_le_one 的顯式假設', '分母不為零')
M('p4-hpt', 'hpt', 'role-local', '0 < P t', 'have hpt 的局部事實', '分母嚴格為正')
M('p4-h1', 'h1', 'role-local', 'P (s ∩ t) * inv (P t) ≤ P t * inv (P t)',
  'have h1 的局部事實', '用交集的單調性')
M('p4-mic', 'mul_inv_cancel', 'role-builtin', 'P t * inv (P t) = 1', 'rw [mul_inv_cancel (P t) ht]',
  '消去倒數')
M('p4-theorem2', 'p_cond_self', 'role-builtin', 'p_cond s s hs = 1', 'theorem p_cond_self',
  '自身條件機率為一')
M('p4-hs', 'hs', 'role-pe', 'P s ≠ 0', 'theorem p_cond_self 的顯式假設', '機率不為零')
M('p4-theorem3', 'bayes', 'role-builtin', 'p_cond s t ht = p_cond t s hs * P s / P t',
  'theorem bayes', 'Bayes 定理')
M('p4-hs2', 'hs', 'role-pe', 'P s ≠ 0', 'theorem bayes 的第一個顯式假設', 'P s 不為零')
M('p4-ht3', 'ht', 'role-pe', 'P t ≠ 0', 'theorem bayes 的第二個顯式假設', 'P t 不為零')
M('p4-ic', 'inter_comm', 'role-builtin', 's ∩ t = t ∩ s', 'rw [inter_comm s t]', '交換交集')

M('p5-theorem', 'p_total', 'role-builtin', 'P s = P (s ∩ t₁) + P (s ∩ t₂)',
  'theorem p_total', '全機率公式（二分割）')
M('p5-s', 's', 'role-pe', 'Set Ω', 'theorem p_total 的第一個顯式參數', '待分解的事件')
M('p5-t1', 't₁', 'role-pe', 'Set Ω', 'theorem p_total 的第二個顯式參數', '第一個分割塊')
M('p5-t2', 't₂', 'role-pe', 'Set Ω', 'theorem p_total 的第三個顯式參數', '第二個分割塊')
M('p5-hcov', 'hcov', 'role-pe', 't₁ ∪ t₂ = univ', 'theorem p_total 的第一個顯式假設', '兩塊覆蓋全集')
M('p5-hdisj', 'hdisj', 'role-pe', 'Disjoint t₁ t₂', 'theorem p_total 的第二個顯式假設', '兩塊互斥')
M('p5-hsplit', 'hsplit', 'role-local', 's = s ∩ t₁ ∪ s ∩ t₂', 'have hsplit 的局部事實', '把 s 拆成兩塊')
M('p5-hd', 'hd', 'role-local', 'Disjoint (s ∩ t₁) (s ∩ t₂)', 'have hd 的局部事實', '拆出的兩塊互斥')
M('p5-a', 'a', 'role-lambda', 'Ω', 'intro a hpair 的量化變數', '任意樣本點')
M('p5-hpair', 'hpair', 'role-lambda', '(a ∈ s ∧ a ∈ t₁) ∧ (a ∈ s ∧ a ∈ t₂)',
  'intro a hpair 的第二個參數', '矛盾前提')
M('p5-h1', 'h1', 'role-local', 'a ∈ s ∧ a ∈ t₁', 'have h1 的局部事實', 'a 在第一塊裡')
M('p5-h2', 'h2', 'role-local', 'a ∈ s ∧ a ∈ t₂', 'have h2 的局部事實', 'a 在第二塊裡')
M('p5-theorem2', 'p_cond_add', 'role-builtin',
  'p_cond (s₁ ∪ s₂) t ht = p_cond s₁ t ht + p_cond s₂ t ht',
  'theorem p_cond_add', '條件機率的可加性')
M('p5-s1', 's₁', 'role-pe', 'Set Ω', 'theorem p_cond_add 的第一個顯式參數', '第一個事件')
M('p5-s2', 's₂', 'role-pe', 'Set Ω', 'theorem p_cond_add 的第二個顯式參數', '第二個事件')
M('p5-h', 'h', 'role-pe', 'Disjoint s₁ s₂', 'theorem p_cond_add 的顯式假設', '兩事件互斥')
M('p5-hsplit2', 'hsplit', 'role-local', '(s₁ ∪ s₂) ∩ t = (s₁ ∩ t) ∪ (s₂ ∩ t)',
  'have hsplit 的局部事實', '分配律')
M('p5-hd2', 'hd', 'role-local', 'Disjoint (s₁ ∩ t) (s₂ ∩ t)', 'have hd 的局部事實', '互斥性傳遞')

M('p6-s', 's', 'role-pe', 'Set Ω', 'theorem p_diff (s t : Set Ω) 的第一個顯式參數', '被減事件')
M('p6-t', 't', 'role-pe', 'Set Ω', 'theorem p_diff 的第二個顯式參數', '被減掉的事件')
M('p6-theorem', 'p_diff', 'role-builtin', 'P (s \\ t) = P s - P (s ∩ t)', 'theorem p_diff', '差集公式')
M('p6-hsplit', 'hsplit', 'role-local', 's = (s ∩ t) ∪ (s \\ t)', 'have hsplit 的局部事實', '拆成交集與差集')
M('p6-a', 'a', 'role-lambda', 'Ω', 'refine Set.ext fun a => ?_ 的量化變數', '任意樣本點')
M('p6-hdisj', 'hdisj', 'role-local', 'Set.Disjoint (s ∩ t) (s \\ t)', 'have hdisj 的局部事實', '兩塊互斥')
M('p6-hp', 'hp', 'role-local', 'P (s ∩ t) + P (s \\ t) = P s', 'have hp 的局部事實', '可加性')

M('p7-setFilter', 'setFilter', 'role-builtin', 'Set α → List α → List α',
  'noncomputable def setFilter (s : Set α) : List α → List α', '依集合過濾列表')
M('p7-s', 's', 'role-pe', 'Set α', 'def setFilter 的第一個顯式參數', '過濾條件')
M('p7-x', 'x', 'role-pe', 'α', 'x :: xs 分支的頭元素', '當前元素')
M('p7-xs', 'xs', 'role-pe', 'List α', 'x :: xs 分支的尾列表', '剩餘元素')
M('p7-theorem', 'setFilter_empty', 'role-builtin', 'setFilter ∅ xs = []', 'theorem setFilter_empty',
  '過濾空集')
M('p7-theorem2', 'length_setFilter_univ', 'role-builtin',
  '(setFilter Set.univ xs).length = xs.length', 'theorem length_setFilter_univ', '過濾全集不改長度')
M('p7-xs2', 'xs', 'role-pe', 'List α', 'theorem length_setFilter_univ 的顯式參數', '原列表')
M('p7-theorem3', 'length_setFilter_union', 'role-builtin',
  '(setFilter (s ∪ t) xs).length = (setFilter s xs).length + (setFilter t xs).length',
  'theorem length_setFilter_union', '計數的可加性')
M('p7-hd', 'hd', 'role-pe', 'Set.Disjoint s t', 'theorem length_setFilter_union 的顯式假設', '兩集合互斥')
M('p7-s2', 's', 'role-pi', 'Set α', 'theorem length_setFilter_union {s t : Set α} 的隱式參數', '左集合')
M('p7-t', 't', 'role-pi', 'Set α', 'theorem length_setFilter_union 的隱式參數', '右集合')
M('p7-hs', 'hs', 'role-case', 's x', 'by_cases hs : s x 的分支綁定', 'x 在 s 裡')
M('p7-htn', 'htn', 'role-local', '¬ t x', 'have htn 的局部事實', '互斥故 x 不在 t 裡')
M('p7-ht', 'ht', 'role-case', 't x', 'by_cases ht : t x 的分支綁定', 'x 在 t 裡')
M('p7-theorem4', 'list_length_pos', 'role-builtin', 'xs ≠ [] → 0 < xs.length',
  'theorem list_length_pos', '非空列表長度為正')
M('p7-uniform', 'uniform', 'role-builtin', 'List α → Set α → Real',
  'noncomputable def uniform (xs : List α) (s : Set α) : Real', '均勻分佈')
M('p7-xs3', 'xs', 'role-pe', 'List α', 'def uniform 的第一個顯式參數', '樣本列表')
M('p7-theorem5', 'uniform_empty', 'role-builtin', 'uniform xs ∅ = 0', 'theorem uniform_empty',
  '空集的機率為零')
M('p7-theorem6', 'uniform_full', 'role-builtin', 'uniform xs Set.univ = 1', 'theorem uniform_full',
  '全集的機率為一')
M('p7-hne', 'hne', 'role-pe', 'xs ≠ []', 'theorem uniform_full 的顯式假設', '列表非空')
M('p7-hpos', 'hpos', 'role-local', '0 < natCast xs.length', 'have hpos 的局部事實', '長度為正')

M('p8-theorem', 'setFilter_ne_nil_of_mem', 'role-builtin',
  '(∃ x, x ∈ xs ∧ s x) → setFilter s xs ≠ []', 'theorem setFilter_ne_nil_of_mem', '支撐引理')
M('p8-h', 'h', 'role-pe', '∃ x, x ∈ xs ∧ s x', 'theorem setFilter_ne_nil_of_mem 的顯式假設',
  '事件命中樣本點')
M('p8-theorem2', 'uniform_pos', 'role-builtin', '0 < uniform xs s', 'theorem uniform_pos',
  '命中則機率嚴格為正')
M('p8-hne', 'hne', 'role-pe', 'xs ≠ []', 'theorem uniform_pos 的顯式假設', '列表非空')
M('p8-s', 's', 'role-pi', 'Set α', 'theorem uniform_pos {s : Set α} 的隱式參數', '事件')
M('p8-h2', 'h', 'role-pe', '∃ x, x ∈ xs ∧ s x', 'theorem uniform_pos 的顯式假設', '事件命中樣本點')
M('p8-h1', 'h1', 'role-local', '0 < natCast (setFilter s xs).length', 'have h1 的局部事實',
  '過濾結果非空故長度為正')
M('p8-h2b', 'h2', 'role-local', '0 < natCast xs.length', 'have h2 的局部事實', '樣本列表非空')
M('p8-model', 'uniformProbSpace', 'role-builtin', 'List α → (xs ≠ []) → ProbSpace α',
  'noncomputable def uniformProbSpace (xs : List α) (hne : xs ≠ []) : ProbSpace α',
  '均勻分佈構成的機率空間')
M('p8-xs', 'xs', 'role-pe', 'List α', 'def uniformProbSpace 的第一個顯式參數', '樣本列表')
M('p8-hne2', 'hne', 'role-pe', 'xs ≠ []', 'def uniformProbSpace 的第二個顯式參數', '列表非空')
M('p8-P', 'P', 'role-builtin', 'Set Ω → Real', 'where P := uniform xs', '機率測度取均勻分佈')
M('p8-nonneg', 'p_nonneg', 'role-builtin', '∀ s, 0 ≤ P s', 'where p_nonneg := …', '驗證非負性')
M('p8-empty', 'p_empty', 'role-builtin', 'P ∅ = 0', 'where p_empty := uniform_empty xs', '驗證空集')
M('p8-full', 'p_full', 'role-builtin', 'P univ = 1', 'where p_full := uniform_full xs hne', '驗證全集')
M('p8-add', 'p_add', 'role-builtin', '∀ s t, Disjoint s t → P s + P t = P (s ∪ t)',
  'where p_add := …', '驗證可加性')
M('p8-s2', 's', 'role-lambda', 'Set α', 'intro s 的量化變數', '任意事件')
M('p8-t', 't', 'role-lambda', 'Set α', 'intro t 的量化變數', '任意事件')
M('p8-hd', 'hd', 'role-lambda', 'Set.Disjoint s t', 'intro hd 的量化變數', '互斥假設')

M('p9-Independent', 'Independent', 'role-builtin', 'Set Ω → Set Ω → Prop',
  'def Independent (s t : Set Ω) : Prop', '獨立性')
M('p9-s', 's', 'role-pe', 'Set Ω', 'def Independent 的第一個顯式參數', '第一個事件')
M('p9-t', 't', 'role-pe', 'Set Ω', 'def Independent 的第二個顯式參數', '第二個事件')
M('p9-theorem', 'independent_symm', 'role-builtin', 'Independent s t → Independent t s',
  'theorem independent_symm', '獨立性對稱')
M('p9-h', 'h', 'role-pe', 'Independent s t', 'theorem independent_symm 的顯式假設', '獨立性假設')
M('p9-theorem2', 'independent_compl_left', 'role-builtin',
  'Independent s t → Independent (compl s) t', 'theorem independent_compl_left', '左側取補集')
M('p9-h2', 'h', 'role-pe', 'Independent s t', 'theorem independent_compl_left 的顯式假設', '獨立性假設')
M('p9-h1', 'h1', 'role-local', 'compl s ∩ t = t \\ s', 'have h1 的局部事實', '交集等於差集')
M('p9-pdiff', 'p_diff', 'role-builtin', 'P (s \\ t) = P s - P (s ∩ t)', 'rw [p_diff t s]', '使用差集公式')
M('p9-theorem3', 'independent_compl_right', 'role-builtin',
  'Independent s t → Independent s (compl t)', 'theorem independent_compl_right', '右側取補集')
M('p9-pdiff2', 'p_diff', 'role-builtin', 'P (s \\ t) = P s - P (s ∩ t)', 'rw [p_diff s t]', '使用差集公式')
M('p9-theorem4', 'independent_iff_cond', 'role-builtin',
  'Independent s t ↔ p_cond s t ht = P s', 'theorem independent_iff_cond', '獨立與條件機率等價')
M('p9-ht', 'ht', 'role-pe', 'P t ≠ 0', 'theorem independent_iff_cond 的顯式假設', '分母不為零')
M('p9-h3', 'h', 'role-lambda', 'P (s ∩ t) = P s * P t', 'constructor 的第一個分支', '獨立性假設')
M('p9-h4', 'h', 'role-lambda', 'P (s ∩ t) * inv (P t) = P s', 'constructor 的第二個分支', '條件機率等於 P s')
M('p9-h1b', 'h1', 'role-local', 'P (s ∩ t) * inv (P t) * P t = P s * P t', 'have h1 的局部事實',
  '兩邊乘上 P t')

M('p10-listSum', 'listSum', 'role-builtin', 'List Real → Real', 'noncomputable def listSum', '列表總和')
M('p10-x', 'x', 'role-pe', 'Real', 'x :: xs 分支的頭元素', '當前元素')
M('p10-xs', 'xs', 'role-pe', 'List Real', 'x :: xs 分支的尾列表', '剩餘元素')
M('p10-theorem', 'listSum_append', 'role-builtin', 'listSum (xs ++ ys) = listSum xs + listSum ys',
  'theorem listSum_append', '總和對串接可拆')
M('p10-xs2', 'xs', 'role-pe', 'List Real', 'theorem listSum_append 的第一個顯式參數', '左列表')
M('p10-ys', 'ys', 'role-pe', 'List Real', 'theorem listSum_append 的第二個顯式參數', '右列表')
M('p10-theorem2', 'listSum_nonneg', 'role-builtin', '(∀ x ∈ xs, 0 ≤ x) → 0 ≤ listSum xs',
  'theorem listSum_nonneg', '非負列表的總和非負')
M('p10-h', 'h', 'role-pe', '∀ x ∈ xs, 0 ≤ x', 'theorem listSum_nonneg 的顯式假設', '逐項非負')
M('p10-theorem3', 'listSum_map_id', 'role-builtin', 'listSum (xs.map fun x => x) = listSum xs',
  'theorem listSum_map_id', '恆等映射不變總和')
M('p10-theorem4', 'listSum_congr', 'role-builtin', '(∀ x ∈ xs, f x = g x) → listSum (xs.map f) = listSum (xs.map g)',
  'theorem listSum_congr', '逐點相等則總和相等')
M('p10-f', 'f', 'role-pi', 'Real → Real', 'theorem listSum_congr {f g : Real → Real} 的隱式參數', '第一個函數')
M('p10-g', 'g', 'role-pi', 'Real → Real', 'theorem listSum_congr 的隱式參數', '第二個函數')
M('p10-h2', 'h', 'role-pe', '∀ x ∈ xs, f x = g x', 'theorem listSum_congr 的顯式假設', '逐點相等')
M('p10-theorem5', 'listSum_add_map', 'role-builtin',
  'listSum (xs.map fun x => f x + g x) = listSum (xs.map f) + listSum (xs.map g)',
  'theorem listSum_add_map', '總和對逐點加法分配')
M('p10-f2', 'f', 'role-pe', 'Real → Real', 'theorem listSum_add_map 的第一個顯式參數', '第一個函數')
M('p10-g2', 'g', 'role-pe', 'Real → Real', 'theorem listSum_add_map 的第二個顯式參數', '第二個函數')
M('p10-theorem6', 'listSum_map_mul_right', 'role-builtin',
  'listSum (xs.map fun x => x * c) = listSum xs * c', 'theorem listSum_map_mul_right', '右乘常數')
M('p10-c', 'c', 'role-pe', 'Real', 'theorem listSum_map_mul_right 的顯式參數', '常數')
M('p10-theorem7', 'listSum_map_mul_neg_left', 'role-builtin',
  'listSum (xs.map fun x => -(c * f x)) = -(c * listSum (xs.map f))',
  'theorem listSum_map_mul_neg_left', '左乘取負')
M('p10-theorem8', 'listSum_map_mul_neg_right', 'role-builtin',
  'listSum (xs.map fun x => -(f x * c)) = -(listSum (xs.map f) * c)',
  'theorem listSum_map_mul_neg_right', '右乘取負')
M('p10-theorem9', 'listSum_mono', 'role-builtin',
  '(∀ x ∈ xs, f x ≤ g x) → listSum (xs.map f) ≤ listSum (xs.map g)', 'theorem listSum_mono', '總和的單調性')
M('p10-theorem10', 'listSum_eq_zero', 'role-builtin',
  '(∀ x ∈ xs, 0 ≤ x) → listSum xs = 0 → ∀ x ∈ xs, x = 0', 'theorem listSum_eq_zero',
  '非負且總和為零則每項為零')
M('p10-h3', 'h', 'role-pe', '∀ x ∈ xs, 0 ≤ x', 'theorem listSum_eq_zero 的第一個顯式假設', '逐項非負')
M('p10-hz', 'hz', 'role-pe', 'listSum xs = 0', 'theorem listSum_eq_zero 的第二個顯式假設', '總和為零')

M('p11-mean', 'mean', 'role-builtin', 'List Real → Real', 'noncomputable def mean (xs : List Real) : Real',
  '平均數')
M('p11-xs', 'xs', 'role-pe', 'List Real', 'def mean 的顯式參數', '資料列表')
M('p11-theorem', 'mean_nonneg', 'role-builtin', '(∀ x ∈ xs, 0 ≤ x) → 0 ≤ mean xs',
  'theorem mean_nonneg', '非負資料的平均數非負')
M('p11-hne', 'hne', 'role-pe', 'xs ≠ []', 'theorem mean_nonneg 的第一個顯式假設', '列表非空')
M('p11-h', 'h', 'role-pe', '∀ x ∈ xs, 0 ≤ x', 'theorem mean_nonneg 的第二個顯式假設', '逐項非負')
M('p11-theorem2', 'mean_mono', 'role-builtin',
  '(∀ x ∈ xs, f x ≤ g x) → mean (xs.map f) ≤ mean (xs.map g)', 'theorem mean_mono', '平均數的單調性')
M('p11-hne2', 'hne', 'role-pe', 'xs ≠ []', 'theorem mean_mono 的第一個顯式假設', '列表非空')
M('p11-f', 'f', 'role-pi', 'Real → Real', 'theorem mean_mono {f g : Real → Real} 的隱式參數', '第一個函數')
M('p11-g', 'g', 'role-pi', 'Real → Real', 'theorem mean_mono 的隱式參數', '第二個函數')
M('p11-h2', 'h', 'role-pe', '∀ x ∈ xs, f x ≤ g x', 'theorem mean_mono 的顯式假設', '逐點比較')

M('p12-variance', 'variance', 'role-builtin', 'List Real → Real',
  'noncomputable def variance (xs : List Real) : Real', '變異數')
M('p12-xs', 'xs', 'role-pe', 'List Real', 'def variance 的顯式參數', '資料列表')
M('p12-theorem', 'listSum_map_const', 'role-builtin',
  'listSum (xs.map fun _ => c) = natCast xs.length * c', 'theorem listSum_map_const', '常數列表的總和')
M('p12-c', 'c', 'role-pe', 'Real', 'theorem listSum_map_const 的顯式參數', '常數值')
M('p12-theorem2', 'mean_map_const', 'role-builtin', 'mean (xs.map fun _ => c) = c',
  'theorem mean_map_const', '常數列表的平均數')
M('p12-hne', 'hne', 'role-pe', 'xs ≠ []', 'theorem mean_map_const 的第一個顯式假設', '列表非空')
M('p12-c2', 'c', 'role-pe', 'Real', 'theorem mean_map_const 的第二個顯式參數', '常數值')
M('p12-theorem3', 'variance_nonneg', 'role-builtin', '0 ≤ variance xs', 'theorem variance_nonneg',
  '變異數非負')
M('p12-xs2', 'xs', 'role-pe', 'List Real', 'theorem variance_nonneg 的顯式參數', '資料列表')
M('p12-mean', 'mean', 'role-builtin', 'List Real → Real', 'show 行的 mean', '平均數')
M('p12-x', 'x', 'role-pe', 'Real', 'cons x xs 分支的頭元素', '當前元素')
M('p12-xs3', 'xs', 'role-pe', 'List Real', 'cons x xs 分支的尾列表', '剩餘元素')

M('p13-theorem', 'mean_congr', 'role-builtin', '(∀ x ∈ xs, f x = g x) → mean (xs.map f) = mean (xs.map g)',
  'theorem mean_congr', '逐點相等則平均數相等')
M('p13-hne', '_hne', 'role-pe', 'xs ≠ []', 'theorem mean_congr 的第一個顯式假設', '列表非空')
M('p13-f', 'f', 'role-pi', 'Real → Real', 'theorem mean_congr {f g : Real → Real} 的隱式參數', '第一個函數')
M('p13-g', 'g', 'role-pi', 'Real → Real', 'theorem mean_congr 的隱式參數', '第二個函數')
M('p13-h', 'h', 'role-pe', '∀ x ∈ xs, f x = g x', 'theorem mean_congr 的顯式假設', '逐點相等')
M('p13-theorem2', 'mean_add_map', 'role-builtin',
  'mean (xs.map fun x => f x + g x) = mean (xs.map f) + mean (xs.map g)',
  'theorem mean_add_map', '平均數對加法分配')
M('p13-f2', 'f', 'role-pe', 'Real → Real', 'theorem mean_add_map 的第一個顯式參數', '第一個函數')
M('p13-g2', 'g', 'role-pe', 'Real → Real', 'theorem mean_add_map 的第二個顯式參數', '第二個函數')
M('p13-theorem3', 'mean_neg_map', 'role-builtin',
  'mean (xs.map fun x => -(f x)) = -(mean (xs.map f))', 'theorem mean_neg_map', '取負與平均可交換')
M('p13-f3', 'f', 'role-pe', 'Real → Real', 'theorem mean_neg_map 的顯式參數', '函數')
M('p13-theorem4', 'variance_eq', 'role-builtin',
  'variance xs = mean (xs.map fun x => Ring.sq x) - Ring.sq (mean xs)', 'theorem variance_eq',
  '變異數的計算公式')
M('p13-xs', 'xs', 'role-pe', 'List Real', 'theorem variance_eq 的第一個顯式參數', '資料列表')
M('p13-hne2', 'hne', 'role-pe', 'xs ≠ []', 'theorem variance_eq 的第二個顯式參數', '列表非空')
M('p13-e1', 'e1', 'role-local', '展開平方', 'have e1 的局部事實', '把 (x - mean)² 展開')
M('p13-e2', 'e2', 'role-local', '分配平均', 'have e2 的局部事實', '用平均數的加法分配')
M('p13-e3', 'e3', 'role-local', '-(mean xs * mean xs)', 'have e3 的局部事實', '線性項被消掉')
M('p13-e4', 'e4', 'role-local', '-(mean xs * mean xs)', 'have e4 的局部事實', '線性項被消掉')
M('p13-e5', 'e5', 'role-local', 'Ring.sq (mean xs)', 'have e5 的局部事實', '常數項的平均數')

M('p14-PairwiseDisjoint', 'PairwiseDisjoint', 'role-builtin', 'List (Set Ω) → Prop',
  'def PairwiseDisjoint : List (Set Ω) → Prop', '事件列表兩兩不相交')
M('p14-Disjoint', 'Disjoint', 'role-builtin', 'Set α → Set α → Prop', 't :: ts\' 分支', '兩集合不相交')
M('p14-theorem', 'mem_foldr_union', 'role-builtin',
  'a ∈ ts.foldr (· ∪ ·) ∅ → ∃ t, t ∈ ts ∧ a ∈ t', 'theorem mem_foldr_union', '聯集的元素來自某個集合')
M('p14-a', 'a', 'role-pe', 'α', 'theorem mem_foldr_union 的第一個顯式參數', '任意元素')
M('p14-ts', 'ts', 'role-pe', 'List (Set α)', 'theorem mem_foldr_union 的第二個顯式參數', '集合列表')
M('p14-h', 'h', 'role-pe', 'a ∈ ts.foldr (· ∪ ·) ∅', 'theorem mem_foldr_union 的顯式假設', '元素在聯集裡')
M('p14-theorem2', 'p_total_list', 'role-builtin',
  'P (s ∩ ts.foldr (· ∪ ·) ∅) = listSum (ts.map fun t => P (s ∩ t))',
  'theorem p_total_list', 'n-ary 全機率公式（相對形式）')
M('p14-s', 's', 'role-pe', 'Set Ω', 'theorem p_total_list 的第一個顯式參數', '待分解的事件')
M('p14-ts2', 'ts', 'role-pe', 'List (Set Ω)', 'theorem p_total_list 的第二個顯式參數', '分割塊列表')
M('p14-hdisj', 'hdisj', 'role-pe', 'PairwiseDisjoint ts', 'theorem p_total_list 的顯式假設',
  '列表兩兩不相交')
M('p14-listSum', 'listSum', 'role-builtin', 'List Real → Real', '右端的 listSum', '列表總和')
M('p14-hdisj2', 'hdisj2', 'role-local', '(∀ s\' ∈ ts, Disjoint t s\') ∧ PairwiseDisjoint ts',
  'have hdisj2 的局部事實', '拆出頭部的不相交性')
M('p14-hd', 'hd', 'role-local', 'Disjoint (s ∩ t) (s ∩ (ts.foldr (· ∪ ·) ∅))',
  'have hd 的局部事實', '頭部與其餘互斥')
M('p14-theorem3', 'p_total_list_univ', 'role-builtin',
  'P s = listSum (ts.map fun t => P (s ∩ t))', 'theorem p_total_list_univ', 'n-ary 全機率公式')
M('p14-hcov', 'hcov', 'role-pe', 'ts.foldr (· ∪ ·) ∅ = univ', 'theorem p_total_list_univ 的第二個顯式假設',
  '聯集為全集')
M('p14-h1', 'h1', 'role-local', 'P s = P (s ∩ univ)', 'have h1 的局部事實', '與全集求交不變')

M('p15-theorem', 'listSum_filter_le', 'role-builtin',
  '(∀ x ∈ xs, 0 ≤ f x) → listSum ((setFilter s xs).map f) ≤ listSum (xs.map f)',
  'theorem listSum_filter_le', '過濾後的總和不超過全部總和')
M('p15-s', 's', 'role-pe', 'Set α', 'theorem listSum_filter_le 的第一個顯式參數', '過濾條件')
M('p15-xs', 'xs', 'role-pe', 'List α', 'theorem listSum_filter_le 的第二個顯式參數', '原列表')
M('p15-f', 'f', 'role-pe', 'α → Real', 'theorem listSum_filter_le 的第三個顯式參數', '被加總的函數')
M('p15-hpos', 'hpos', 'role-pe', '∀ x ∈ xs, 0 ≤ f x', 'theorem listSum_filter_le 的顯式假設',
  '函數值非負')
M('p15-theorem2', 'mem_setFilter_iff', 'role-builtin', 'x ∈ setFilter s xs → x ∈ xs ∧ s x',
  'theorem mem_setFilter_iff', '過濾結果的元素特徵')
M('p15-x', 'x', 'role-pi', 'α', 'theorem mem_setFilter_iff {x : α} 的隱式參數', '任意元素')
M('p15-h', 'h', 'role-pe', 'x ∈ setFilter s xs', 'theorem mem_setFilter_iff 的顯式假設', '元素在過濾結果裡')
M('p15-theorem3', 'listSum_ge_mul_const', 'role-builtin',
  '(∀ x ∈ ys, c ≤ x) → natCast ys.length * c ≤ listSum ys', 'theorem listSum_ge_mul_const',
  '總和的下界')
M('p15-c', 'c', 'role-pe', 'Real', 'theorem listSum_ge_mul_const 的顯式參數', '下界常數')
M('p15-h2', 'h', 'role-pe', '∀ x ∈ ys, c ≤ x', 'theorem listSum_ge_mul_const 的顯式假設', '逐項不小于 c')
M('p15-theorem4', 'le_div_iff_mul_le', 'role-builtin', 'a ≤ b / c ↔ a * c ≤ b',
  'theorem le_div_iff_mul_le', '除法轉乘法')
M('p15-hc', 'hc', 'role-pe', '0 < c', 'theorem le_div_iff_mul_le 的顯式假設', '除數為正')

M('p16-expectation', 'expectation', 'role-builtin', 'List α → (α → Real) → Real',
  'noncomputable def expectation (xs : List α) (f : α → Real) : Real', '期望值')
M('p16-xs', 'xs', 'role-pe', 'List α', 'def expectation 的第一個顯式參數', '樣本列表')
M('p16-f', 'f', 'role-pe', 'α → Real', 'def expectation 的第二個顯式參數', '隨機變數')
M('p16-theorem', 'markov', 'role-builtin',
  'uniform xs (fun x => c ≤ f x) ≤ expectation xs f / c', 'theorem markov', 'Markov 不等式')
M('p16-xs2', 'xs', 'role-pe', 'List α', 'theorem markov 的第一個顯式參數', '樣本列表')
M('p16-hne', 'hne', 'role-pe', 'xs ≠ []', 'theorem markov 的第二個顯式參數', '列表非空')
M('p16-f2', 'f', 'role-pe', 'α → Real', 'theorem markov 的第三個顯式參數', '隨機變數')
M('p16-hpos', 'hpos', 'role-pe', '∀ x ∈ xs, 0 ≤ f x', 'theorem markov 的第一個顯式假設', '變數非負')
M('p16-c', 'c', 'role-pe', 'Real', 'theorem markov 的第二個顯式假設', '門檻')
M('p16-hc', 'hc', 'role-pe', '0 < c', 'theorem markov 的第三個顯式假設', '門檻為正')
M('p16-hexp', 'hexp', 'role-local', 'expectation xs f = listSum (xs.map f) * inv (natCast xs.length)',
  'have hexp 的局部事實', '展開期望值定義')
M('p16-huniform', 'huniform', 'role-local', 'uniform 的展開式', 'have huniform 的局部事實',
  '展開均勻分佈')
M('p16-h1', 'h1', 'role-local', '倒數與 c 可交換', 'have h1 的局部事實', '整理乘法順序')
M('p16-hcount', 'hcount', 'role-local',
  'natCast ((setFilter (fun x => c ≤ f x) xs).map f).length * c ≤ listSum (…)',
  'have hcount 的局部事實', '超門檻部分的下界')
M('p16-hall', 'hall', 'role-local', 'listSum ((setFilter …).map f) ≤ listSum (xs.map f)',
  'have hall 的局部事實', '過濾後總和不超過全部')

M('p17-theorem', 'mean_add_const', 'role-builtin',
  'mean (xs.map fun x => x + c) = mean xs + c', 'theorem mean_add_const', '平均數平移不變性')
M('p17-xs', 'xs', 'role-pe', 'List Real', 'theorem mean_add_const 的第一個顯式參數', '資料列表')
M('p17-hne', 'hne', 'role-pe', 'xs ≠ []', 'theorem mean_add_const 的第二個顯式假設', '列表非空')
M('p17-c', 'c', 'role-pe', 'Real', 'theorem mean_add_const 的第三個顯式參數', '平移量')
M('p17-hexp', 'hexp', 'role-local', '∀ ys, ys ≠ [] → mean ys = listSum ys * inv (natCast ys.length)',
  'have hexp 的局部事實', '展開平均數定義')
M('p17-hne2', "hne'", 'role-local', '(xs.map fun x => x + c) ≠ []', 'have hne\' 的局部事實', '平移後仍非空')
M('p17-theorem2', 'chebyshev', 'role-builtin',
  'uniform xs (fun x => c ≤ Ring.sq (x - mean xs)) ≤ variance xs / c', 'theorem chebyshev',
  'Chebyshev 不等式')
M('p17-xs2', 'xs', 'role-pe', 'List Real', 'theorem chebyshev 的第一個顯式參數', '資料列表')
M('p17-hne3', 'hne', 'role-pe', 'xs ≠ []', 'theorem chebyshev 的第二個顯式參數', '列表非空')
M('p17-c2', 'c', 'role-pe', 'Real', 'theorem chebyshev 的第三個顯式參數', '容差')
M('p17-hc', 'hc', 'role-pe', '0 < c', 'theorem chebyshev 的第四個顯式參數', '容差為正')
M('p17-variance', 'variance', 'role-builtin', 'List Real → Real', '右端的 variance xs', '變異數')
M('p17-markov', 'markov', 'role-builtin', 'theorem markov', '套用 Markov 不等式', '把平方偏差當隨機變數')
M('p17-sq', 'sq_nonneg', 'role-builtin', '∀ a, 0 ≤ a * a', 'theorem sq_nonneg (x - mean xs)',
  '平方非負')

# --------------------------------------------------------------- 輸出
import json
lines = ['/* ---------- 變數 metadata（ProbStat.lean）---------- */',
         'window.PAGE = {', '  vars: {']
for mid, v in P.vars.items():
    lines.append('  %s: {n:%s, r:%s, t:%s, b:%s, u:%s},' % (
        json.dumps(mid, ensure_ascii=False), json.dumps(v['n'], ensure_ascii=False),
        json.dumps(v['r'], ensure_ascii=False), json.dumps(v['t'], ensure_ascii=False),
        json.dumps(v['b'], ensure_ascii=False), json.dumps(v['u'], ensure_ascii=False)))
lines += ['  }', '};']
open(os.path.join(HERE, 'probstat-vars.js'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')

with open(os.path.join(HERE, 'parts', 'prob_blocks.txt'), 'w', encoding='utf-8') as f:
    for key, html in P.blocks:
        f.write('@@@%s\n%s\n' % (key, html))
print('blocks:', len(P.blocks), 'vars:', len(P.vars))
