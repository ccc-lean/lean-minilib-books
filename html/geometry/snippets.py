#!/usr/bin/env python3
"""《幾何學：從座標到定理》的 Lean 片段索引表。

格式：(模組, 起點 regex, 終點 regex, [選項])。
終點可寫成 ``'@next'``：表示取到下一個頂層宣告之前（含完整證明）。
"""

S = {}

# ------------------------------------------------------------------ 第 1 章
S['geo_file_head'] = ('Geometry', r'^/-$', r'^import Minilib\.Matrix$')
S['geo_point'] = ('Geometry', r'^def Point := Real × Real$', r'^def Point := Real × Real$')

# ------------------------------------------------------------------ 第 2 章
S['geo_defs'] = ('Geometry', r'^noncomputable def distSq \(p q : Point\)',
                 r'^def collinear \(p q r : Point\) : Prop := cross \(subP q p\) \(subP r p\) = 0$',
                 {'trim': False})
S['geo_dot_comm'] = ('Geometry', r'^theorem dot_comm \(u v : Point\)', r'@next')
S['geo_cross_comm'] = ('Geometry', r'^theorem cross_comm \(u v : Point\)', r'@next')
S['geo_cross_self'] = ('Geometry', r'^theorem cross_self \(u : Point\)', r'@next')
S['geo_distSq_eq_dot_self'] = ('Geometry', r'^theorem distSq_eq_dot_self \(p q : Point\)', r'@next')
S['geo_dot_add_left'] = ('Geometry', r'^theorem dot_add_left \(u v w : Point\)', r'@next')
S['geo_dot_add_right'] = ('Geometry', r'^theorem dot_add_right \(u v w : Point\)', r'@next')

# ------------------------------------------------------------------ 第 3 章
S['geo_distSq_nonneg'] = ('Geometry', r'^theorem distSq_nonneg \(p q : Point\)', r'@next')
S['geo_distSq_eq_zero_iff'] = ('Geometry', r'^theorem distSq_eq_zero_iff \(p q : Point\)', r'@next')
S['geo_dist'] = ('Geometry', r'^noncomputable def dist \(p q : Point\)', r'@next')
S['geo_dist_triangle'] = ('Geometry', r'^theorem dist_triangle \(p q r : Point\)', r'@next')
S['geo_dist_eq_zero_iff'] = ('Geometry', r'^theorem dist_eq_zero_iff \(p q : Point\)', r'@next')

# ------------------------------------------------------------------ 第 4 章
S['geo_collinear_left'] = ('Geometry', r'^theorem collinear_left \(p q : Point\)', r'@next')
S['geo_subP_self'] = ('Geometry', r'^theorem subP_self \(p : Point\)', r'@next')
S['geo_subP_zero_left'] = ('Geometry', r'^theorem subP_zero_left \(p : Point\)', r'@next')

# ------------------------------------------------------------------ 第 5 章
S['geo_dot_add_pneg_self'] = ('Geometry', r'^theorem dot_add_pneg_self \(u w : Point\)', r'@next')
S['geo_pythagoras'] = ('Geometry', r'^theorem pythagoras \(p q r : Point\)', r'@next')
S['geo_pythagoras_converse'] = ('Geometry', r'^theorem pythagoras_converse \(p q r : Point\)', r'@next')
S['geo_dot_add_self'] = ('Geometry', r'^theorem dot_add_self \(u w : Point\)', r'@next')
S['geo_parallelogram'] = ('Geometry', r'^theorem parallelogram \(u w : Point\)', r'@next')

# ------------------------------------------------------------------ 第 6 章
S['geo_sq_sub_sub'] = ('Geometry', r'^theorem sq_sub_sub \(x y z : Real\)', r'@next')
S['geo_law_of_cosines'] = ('Geometry', r'^theorem law_of_cosines \(p q r : Point\)', r'@next')

# ------------------------------------------------------------------ 第 7 章
S['geo_scale'] = ('Geometry', r'^noncomputable def scale \(c : Real\) \(u : Point\)', r'@next')
S['geo_dot_scale_left'] = ('Geometry', r'^theorem dot_scale_left \(c : Real\) \(u v : Point\)', r'@next')
S['geo_distSq_scale'] = ('Geometry', r'^theorem distSq_scale \(c : Real\) \(p q : Point\)', r'@next')
S['geo_collinear_scale'] = ('Geometry', r'^theorem collinear_scale \(c : Real\) \(p q r : Point\)', r'@next')

# ------------------------------------------------------------------ 第 8 章
S['geo_midpoint'] = ('Geometry', r'^noncomputable def midpoint \(p q : Point\)', r'@next')
S['geo_subP_midpoint_left'] = ('Geometry', r'^theorem subP_midpoint_left \(p q : Point\)', r'@next')
S['geo_apollonius_coord'] = ('Geometry', r'^theorem apollonius_coord \(x a b k : Real\)', r'@next')
S['geo_apollonius'] = ('Geometry', r'^theorem apollonius \(P A B : Point\)', r'@next')
S['geo_equidist_of_dot'] = ('Geometry', r'^theorem equidist_of_dot \(A B : Point\)', r'@next')
S['geo_circumcenter_exists'] = ('Geometry', r'^theorem circumcenter_exists \(A B C : Point\)', r'@next')

# ------------------------------------------------------------------ 第 9 章
S['geo_thales'] = ('Geometry', r'^theorem thales \(A B C : Point\)', r'@next')

# ----------------------------------------------------------------- 第 10 章
S['pc_defs'] = ('PlaneCurve',
                r"^noncomputable def curvNum \(x' y' x'' y'' : Real → Real\) \(t : Real\) : Real := x' t \* y'' t - y' t \* x'' t$",
                r"^noncomputable def arcLength \(x' y' : Real → Real\) \(a b : Real\) : Real := integral \(speed x' y'\) a b$")
S['pc_circle_speed'] = ('PlaneCurve', r'^theorem circle_speed \{r : Real\}', r'@next')
S['pc_circle_curvature'] = ('PlaneCurve', r'^theorem circle_curvature \{r : Real\}', r'@next')
S['pc_circle_arcLength'] = ('PlaneCurve', r'^theorem circle_arcLength \{r : Real\}', r'@next')
S['pc_line_curvNum'] = ('PlaneCurve', r'^theorem line_curvNum \(u v t : Real\)', r'@next')
S['pc_graph_curvNum'] = ('PlaneCurve', r"^theorem graph_curvNum \(f' f'' : Real → Real\)", r'@next')
S['cr_curvNum_rot'] = ('CurveRigid', r'^theorem curvNum_rot \{c s : Real\}', r'@next')
S['cr_speedSq_rot'] = ('CurveRigid', r'^theorem speedSq_rot \{c s : Real\}', r'@next')
S['cr_curvature_rot'] = ('CurveRigid', r'^theorem curvature_rot \{c s : Real\}', r'@next')
S['cr_graph_curvature'] = ('CurveRigid', r"^theorem graph_curvature \(f' f'' : Real → Real\)", r'@next')
