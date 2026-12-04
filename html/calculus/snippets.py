#!/usr/bin/env python3
"""Lean 片段索引表。

每個片段 = (模組, 起點 regex, 終點 regex, 終點第幾個相符)。
起點 regex 必須在模組中**唯一命中**；終點則取從起點往後第 n 個命中。

如此一來：原始碼插入／刪除行時不必重算行號，只要錨點文字沒被改掉即可。
"""

# ----------------------------------------------------------------- 匯入彙總
S = {}

S['intro_map'] = ('Calculus', r'^/-', r'^import Minilib\.RealAnalysis$')

# ------------------------------------------------------------------- 第 2 章
S['real_axioms'] = ('Real', r'^axiom Real : Type$', r'^attribute \[instance\] instLinearOrderedFieldReal$')
S['real_natcast'] = ('Real', r'^noncomputable def natCast : Nat → Real$',
                      r'^noncomputable instance \(n : Nat\) : OfNat Real \(n \+ 2\) :=')
S['real_completeness'] = ('Real', r'^axiom completeness \(s : Set Real\) :$', r'L ≤ b\)$')
S['real_archimedean'] = ('Real', r'^theorem archimedean \(x : Real\)', r'^    grind$')
S['real_sup_spec'] = ('Real', r'^theorem exists_lt_of_sup', r'^  grind$')
S['real_sqrt2'] = ('Real', r'^theorem sqrt2_exists', r'sqrt2_not_lt hL0 hL\)')

# ------------------------------------------------------------------- 第 3 章
S['distspace'] = ('Limits', r'^class DistSpace \(X : Type\)', r'^  dist : X → X → F$')
S['lim_def'] = ('Limits', r'^def TendsTo \(f : X → F\)', r'abs \(f x - L\) < ε$')
S['lim_const'] = ('Limits', r'^theorem lim_const \(c : F\)', r'^  ⟨1, zero_lt_one')
S['lim_add'] = ('Limits', r'^theorem lim_add \{f g : X → F\}', r'^  grind \[abs\]$')
S['lim_mul'] = ('Limits', r'^theorem lim_mul \{f g : X → F\}', r'^  grind$')
S['lim_unique'] = ('Limits', r'^theorem lim_unique \{f : F → F\}', r'^  lim_unique_of \(notIsolated_self a\) hL hM$')
S['lim_squeeze'] = ('Limits', r'^theorem tendsTo_squeeze \{f g h : X → F\}', r'^  exact abs_sub_lt_of_lt')

# ------------------------------------------------------------------- 第 4 章
S['cont_def'] = ('Limits', r'^def ContinuousAt \(f : X → F\)', r'^  TendsTo f a \(f a\)$')
S['cont_on'] = ('Limits', r'^def ContinuousOn \(f : F → F\)', r'^  ∀ x, a ≤ x → x ≤ b → ContinuousAt f x$')
S['deriv_cont'] = ('Limits', r'^theorem deriv_continuous \{f : F → F\}', r'^  rw \[Ring\.add_comm \(f a\) \(f x - f a\), Ring\.sub_add_cancel\]$')

# ------------------------------------------------------------------- 第 5 章
S['deriv_def'] = ('Limits', r'^def HasDerivAt \(f : F → F\)', r'^  TendsTo \(fun x => \(f x - f a\) / \(x - a\)\) a f\'$')
S['deriv_const'] = ('Limits', r'^theorem deriv_const \(c a : F\)', r'^  rw \[Ring\.sub_self')
S['deriv_id'] = ('Limits', r'^theorem deriv_id \(a : F\)', r'^  exact \(Field\.div_self')
S['deriv_add'] = ('Limits', r'^theorem deriv_add \{f g : F → F\}', r'^  rw \[CommRing\.add_sub_add, Field\.div_add_distrib\]$')
S['deriv_mul'] = ('Limits', r'^theorem deriv_mul \{f g : F → F\}', r'^  rw \[heq, Field\.div_add_distrib')
S['deriv_comp'] = ('Limits', r'^theorem deriv_comp \{f g : F → F\}', r'^      \(f x - f a\) \(x - a\) \(fun h => hne')
S['deriv_inv'] = ('Limits', r'^theorem deriv_inv \{f : F → F\}', r'^  grind$')
S['deriv_npow'] = ('RealAnalysis', r'^theorem deriv_npow \(n : Nat\) \(a : Real\)', r'^    show natCast n \* npow a \(n - 1\) \* a')

# ------------------------------------------------------------------- 第 6 章
S['fermat'] = ('Limits', r'^theorem fermat \{f : F → F\}', r'^    exact key \(c \+ half')
S['rolle'] = ('RealAnalysis', r'^theorem rolle \{g g\' : Real → Real\}', r'^  exact ⟨c, hca, hcb, lim_unique')
S['mvt'] = ('RealAnalysis', r'^theorem MVT \{f f\' : Real → Real\}', r'^  exact ⟨c, hac, hcb, by rw \[← hk\]')
S['mvt_sub'] = ('RealAnalysis', r'^theorem mvt_sub \{f f\' : Real → Real\}', r'^  obtain ⟨c, hxc, hcy, hc⟩ := MVT')
S['monotone_of_deriv_nonneg'] = ('RealAnalysis', r'^theorem monotone_of_deriv_nonneg', r'^theorem strictMono_of_deriv_pos')
S['const_of_deriv_zero'] = ('RealAnalysis', r'^theorem const_of_deriv_zero', r'^theorem cauchy_mvt')

# ------------------------------------------------------------------- 第 7 章
S['evt'] = ('RealAnalysis', r'^theorem EVT \{f : Real → Real\}', r'^  obtain ⟨x, hax, hxb, hx⟩ := hattain')
S['evt_min'] = ('RealAnalysis', r'^theorem EVT_min \{f : Real → Real\}', r'^  exact ⟨x, hax, hxb, fun y hay hyb => by have := hx y hay hyb; grind⟩')
S['ivt'] = ('RealAnalysis', r'^theorem IVT \{f : Real → Real\}', r'^  exact ⟨s, hSA, hSB, le_antisymm')
S['darboux'] = ('RealAnalysis', r'^theorem darboux \{f f\' : Real → Real\}', r'^  exact ⟨x0, hxa, hxb\', by grind⟩$')
S['heine_cantor'] = ('RealAnalysis', r'^theorem heine_cantor \{f : Real → Real\}', r'^      exact hnear h\.right h\.left$')

# ------------------------------------------------------------------- 第 8 章
S['exp_def'] = ('Series', r'^noncomputable def expTerm \(x : Real\)', r'^  \| n \+ 1 => expTerm x n \* x \* inv \(natCast n \+ 1\)$')
S['exp_summable'] = ('Series', r'^theorem exp_summable \(x : Real\)', r'^  exact hasSum_of_abs habs')
S['exp_defn'] = ('Series', r'^noncomputable def exp \(x : Real\)', r'^noncomputable def exp \(x : Real\) : Real := Classical\.choose \(exp_summable x\)$')
S['exp_add'] = ('Exp', r'^theorem exp_add \(x y : Real\)', r'^theorem exp_neg \(x : Real\)')
S['exp_deriv'] = ('Exp', r'^theorem deriv_exp \(x : Real\)', r'^theorem eq_of_deriv_zero')
S['exp_pos'] = ('Exp', r'^theorem exp_pos \(x : Real\)', r'^theorem exp_add')
S['log_def'] = ('Log', r'^noncomputable def log \(y : Real\)', r'^  if h : 0 < y then Classical\.choose \(exists_exp_eq h\) else 0$')
S['log_deriv'] = ('Log', r'^theorem deriv_log \{y : Real\}', r'^  rwa \[exp_log hy\] at h')
S['sin_def'] = ('Trig', r'^noncomputable def sin \(x : Real\)', r'^noncomputable def cos \(x : Real\) : Real := psum \(fun n => \(cs n\)\.2 \* expTerm x n\)$', {'trim': False})
S['sin_deriv'] = ('Trig', r'^theorem deriv_sin \(x : Real\)', r'^theorem deriv_cos \(x : Real\)')
S['sin_pyth'] = ('Trig', r'^theorem sin_sq_add_cos_sq \(x : Real\)', r'^  rw \[eq_of_deriv_zero hd x')

# ------------------------------------------------------------------- 第 9 章
S['partial_sum'] = ('Series', r'^noncomputable def partialSum \(u : Nat → Real\)', r'^  \| n \+ 1 => partialSum u n \+ u n$')
S['has_sum'] = ('Series', r'^def HasSum \(u : Nat → Real\)', r'^def HasSum \(u : Nat → Real\) \(S : Real\) : Prop := SeqTendsTo \(partialSum u\) S$')
S['ratio_test'] = ('Series', r'^theorem hasSum_of_ratio_le \{u : Nat → Real\}', r'^theorem ratio_test \{u : Nat → Real\}')
S['geom'] = ('Series', r'^theorem hasSum_geom \{r : Real\}', r'^  exact hlim')
S['alternating'] = ('Series', r'^theorem alternating_series \{a : Nat → Real\}', r'^    rw \[hO\]; exact h2 q \(by omega\)$')
S['harm_diverges'] = ('Series', r'^theorem harmonic_diverges', r'^  exact lt_irrefl S \(lt_of_lt_of_le h2 \(hbd \(2 \^ k\)\)\)')

# ------------------------------------------------------------------ 第 10 章
S['rsum'] = ('Integral', r'^noncomputable def rsum \(f : Real → Real\)', r'^  \| a, y :: t => f a \* \(y - a\) \+ rsum f y t$')
S['integral_def'] = ('Integral', r'^noncomputable def integral \(f : Real → Real\)', r'^  if h : ∃ L, SeqTendsTo \(R f a b\) L then Classical\.choose h else 0$')
S['integral_const'] = ('Integral', r'^theorem integral_const \(c a b : Real\)', r'^  rw \[e\]; exact seq_const _')
S['integral_mono'] = ('Integral', r'^theorem integral_mono \{f g : Real → Real\}', r'^  rwa \[zero_add, add_assoc, add_left_neg, add_zero\] at this')
S['integral_bounds'] = ('Integral', r'^theorem integral_bounds \{f : Real → Real\}', r'^  · rw \[← integral_const M a b\]; exact integral_mono hab hf \(hc M\) hM')
S['integral_add_interval'] = ('Integral', r'^theorem integral_add_interval \{f : Real → Real\}', r'^  rw \[← this\]; grind$')

# ------------------------------------------------------------------ 第 11 章
S['taylor2'] = ('RealAnalysis', r'^theorem taylor2 \{f f\' f\'\' : Real → Real\}', r'^  grind$')
S['taylor'] = ('TaylorN', r'^theorem taylor \(f : Nat → Real → Real\)', r'^  rw \[← hMf, hM\]; grind')
S['exp_taylor'] = ('TaylorN', r'^theorem exp_taylor \{x : Real\}', r'^  rw \[← e, h, show x - 0 = x by grind\]')
S['lhopital'] = ('RealAnalysis', r'^theorem lhopital \{f g f\' g\' : Real → Real\}', r'^    exact h1 c hca\.right \(lt_trans \(abs_sub_lt_left hxc \(le_of_lt hca\)\) hx1\)$')
S['cauchy_mvt'] = ('RealAnalysis', r'^theorem cauchy_mvt \{f g f\' g\' : Real → Real\}', r'^  exact ⟨c, hac, hcb, sub_eq_zero hc⟩')

# ------------------------------------------------------------------ 第 12 章
S['fderiv_def'] = ('FDeriv', r'^def HasFDerivAt \(f : Point → Real\)', r'^    abs \(f q - f p - dot g \(subP q p\)\) ≤ ε \* boxDist q p$')
S['fderiv_grad'] = ('FDeriv', r'^theorem fderiv_grad \{f : Point → Real\}', r'^theorem fderiv_continuousAt')
S['fderiv_partialX'] = ('FDeriv', r'^theorem fderiv_partialX \{f : Point → Real\}', r'^theorem fderiv_partialY')
S['fixed_point'] = ('RealAnalysis', r'^theorem fixed_point \{f : Real → Real\}', r'^  exact ⟨c, hac, hcb, \(sub_eq_zero hc\)\.symm⟩')
