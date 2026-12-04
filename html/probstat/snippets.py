# -*- coding: utf-8 -*-
"""《機率統計：從公理到中央極限定理》的 Lean 片段索引表。

格式：(模組, 起點 regex, 終點 regex[, opts])
  * 終點寫 '@decl' 表示取到下一個頂層宣告之前（含完整證明）。
  * opts 可傳 {'trim': False} 以保留整段（用於 class / structure 的欄位）。
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))), 'tools'))

S = {}

# ------------------------------------------------------------------ Prob
S['ps_file_head'] = ('Prob', r'^/-$', r'^import Minilib\.Real$')
S['ps_disjoint'] = ('Prob', r'^def Set\.Disjoint', '@decl')
S['ps_probspace'] = ('Prob', r'^class ProbSpace \(Ω : Type\) where$',
                     r'^  p_add : ∀ s t : Set Ω, Set\.Disjoint s t → P s \+ P t = P \(s ∪ t\)$')
S['ps_p_add_compl'] = ('Prob', r'^theorem p_add_compl', '@decl')
S['ps_p_compl'] = ('Prob', r'^theorem p_compl \(s : Set Ω\) : P \(compl s\) = 1 - P s := by$', '@decl')
S['ps_p_le_one'] = ('Prob', r'^theorem p_le_one', '@decl')
S['ps_p_mono'] = ('Prob', r'^theorem p_mono', '@decl')
S['ps_p_union'] = ('Prob', r'^theorem p_union \(s t : Set Ω\) : P \(s ∪ t\) = P s \+ P t - P \(s ∩ t\) := by$', '@decl')
S['ps_p_union_le'] = ('Prob', r'^theorem p_union_le', '@decl')
S['ps_p_inter_le_left'] = ('Prob', r'^theorem p_inter_le_left', '@decl')
S['ps_p_cond'] = ('Prob', r'^noncomputable def p_cond', '@decl')
S['ps_p_cond_le_one'] = ('Prob', r'^theorem p_cond_le_one', '@decl')
S['ps_p_cond_self'] = ('Prob', r'^theorem p_cond_self', '@decl')
S['ps_bayes'] = ('Prob', r'^theorem bayes', '@decl')
S['ps_p_total'] = ('Prob', r'^theorem p_total', '@decl')
S['ps_p_cond_add'] = ('Prob', r'^theorem p_cond_add', '@decl')
S['ps_p_diff'] = ('Prob', r'^theorem p_diff \(s t : Set Ω\) : P \(s \\ t\) = P s - P \(s ∩ t\) := by$', '@decl')
S['ps_independent'] = ('Prob', r'^def Independent \(s t : Set Ω\) : Prop := P \(s ∩ t\) = P s \* P t$', '@decl')
S['ps_independent_symm'] = ('Prob', r'^theorem independent_symm', '@decl')
S['ps_independent_compl_left'] = ('Prob', r'^theorem independent_compl_left', '@decl')
S['ps_independent_compl_right'] = ('Prob', r'^theorem independent_compl_right', '@decl')
S['ps_independent_iff_cond'] = ('Prob', r'^theorem independent_iff_cond', '@decl')

# ----------------------------------------------------------------- Stats
S['st_file_head'] = ('Stats', r'^/-$', r'^import Minilib\.Real$')
S['st_listSum'] = ('Stats', r'^noncomputable def listSum : List Real → Real$',
                   r'^  \| x :: xs => x \+ listSum xs$')
S['st_listSum_append'] = ('Stats', r'^theorem listSum_append', '@decl')
S['st_listSum_nonneg'] = ('Stats', r'^theorem listSum_nonneg', '@decl')
S['st_listSum_add_map'] = ('Stats', r'^theorem listSum_add_map', '@decl')
S['st_listSum_mono'] = ('Stats', r'^theorem listSum_mono', '@decl')
S['st_mean'] = ('Stats', r'^noncomputable def mean \(xs : List Real\) : Real :=$',
                r'^  listSum xs / natCast xs\.length$')
S['st_mean_nonneg'] = ('Stats', r'^theorem mean_nonneg', '@decl')
S['st_mean_mono'] = ('Stats', r'^theorem mean_mono', '@decl')
S['st_variance'] = ('Stats', r'^noncomputable def variance \(xs : List Real\) : Real :=$',
                    r'^  mean \(xs\.map fun x => Ring\.sq \(x - mean xs\)\)$')
S['st_variance_nonneg'] = ('Stats', r'^theorem variance_nonneg', '@decl')
S['st_mean_add_map'] = ('Stats', r'^theorem mean_add_map', '@decl')
S['st_mean_neg_map'] = ('Stats', r'^theorem mean_neg_map', '@decl')
S['st_variance_eq'] = ('Stats', r'^theorem variance_eq', '@decl')

# --------------------------------------------------------------- Measure
S['ms_file_head'] = ('Measure', r'^/-$', r'^import Minilib\.Series$')
S['ms_pairwise'] = ('Measure', r'^def Pairwise', '@decl')
S['ms_finitemeasure'] = ('Measure', r'^structure FiniteMeasure \(M : SigmaAlgebra α\) where$',
                         r'^    HasSum \(fun n => μ \(A n\)\) \(μ \(iUnion A\)\)$')
S['ms_pairSeq'] = ('Measure', r'^def pairSeq', '@decl')
S['ms_eventually_const_hasSum'] = ('Measure', r'^theorem eventually_const_hasSum', '@decl')
S['ms_add_disjoint'] = ('Measure', r'^theorem add_disjoint', '@decl')
S['ms_measure_diff'] = ('Measure', r'^theorem measure_diff', '@decl')
S['ms_mono'] = ('Measure', r'^theorem mono ', '@decl')
S['ms_le_univ'] = ('Measure', r'^theorem le_univ', '@decl')
S['ms_union_le'] = ('Measure', r'^theorem union_le', '@decl')

# ---------------------------------------------------------- DiscreteProb
S['dp_file_head'] = ('DiscreteProb', r'^/-$', r'^import Minilib\.Sequence$')
S['dp_setFilter'] = ('DiscreteProb', r'^noncomputable def setFilter', '@decl')
S['dp_length_setFilter_union'] = ('DiscreteProb', r'^theorem length_setFilter_union', '@decl')
S['dp_uniform'] = ('DiscreteProb', r'^noncomputable def uniform \(xs : List α\) \(s : Set α\) : Real :=$',
                   r'^  natCast \(setFilter s xs\)\.length / natCast xs\.length$')
S['dp_uniform_empty'] = ('DiscreteProb', r'^theorem uniform_empty', '@decl')
S['dp_uniform_full'] = ('DiscreteProb', r'^theorem uniform_full', '@decl')
S['dp_uniform_probspace'] = ('DiscreteProb', r'^noncomputable def uniformProbSpace', '@decl')
S['dp_pairwise_disjoint'] = ('DiscreteProb', r'^def PairwiseDisjoint', '@decl')
S['dp_p_total_list'] = ('DiscreteProb', r'^theorem p_total_list \(s : Set Ω\)', '@decl')
S['dp_p_total_list_univ'] = ('DiscreteProb', r'^theorem p_total_list_univ', '@decl')
S['dp_expectation'] = ('DiscreteProb', r'^noncomputable def expectation', '@decl')
S['dp_expectation_add'] = ('DiscreteProb', r'^theorem expectation_add', '@decl')
S['dp_expectation_const_mul'] = ('DiscreteProb', r'^theorem expectation_const_mul', '@decl')
S['dp_markov'] = ('DiscreteProb', r'^theorem markov ', '@decl')
S['dp_mean_add_const'] = ('DiscreteProb', r'^theorem mean_add_const', '@decl')
S['dp_chebyshev'] = ('DiscreteProb', r'^theorem chebyshev ', '@decl')
S['dp_variance_add_const'] = ('DiscreteProb', r'^theorem variance_add_const', '@decl')
S['dp_variance_const_mul'] = ('DiscreteProb', r'^theorem variance_const_mul', '@decl')
S['dp_binomPmf'] = ('DiscreteProb', r'^noncomputable def binomPmf', '@decl')
S['dp_binomPmf_nonneg'] = ('DiscreteProb', r'^theorem binomPmf_nonneg', '@decl')
S['dp_binomPmf_sum'] = ('DiscreteProb', r'^theorem binomPmf_sum', '@decl')
S['dp_binom_mean'] = ('DiscreteProb', r'^theorem binom_mean', '@decl')
S['dp_binom_fact2'] = ('DiscreteProb', r'^theorem binom_fact2', '@decl')
S['dp_binom_var'] = ('DiscreteProb', r'^theorem binom_var', '@decl')
S['dp_binom_chebyshev'] = ('DiscreteProb', r'^open scoped Classical in$',
                            r'^    exact mul_nonneg \(sq_nonneg d\) hq$',
                            {'start_occ': 1})
S['dp_devProb'] = ('DiscreteProb', r'^open scoped Classical in$',
                    r'^  sumRange \(fun k => if natCast n \* ε ≤ abs \(natCast k - natCast n \* p\) then binomPmf n p k else 0\) \(n \+ 1\)$',
                    {'start_occ': 2})
S['dp_weak_lln'] = ('DiscreteProb', r'^theorem weak_lln \{p ε : Real\}', '@decl')
S['dp_weak_lln_tendsTo'] = ('DiscreteProb', r'^theorem weak_lln_tendsTo', '@decl')

# -------------------------------------------------------------- Binomial
S['bn_file_head'] = ('Binomial', r'^/-$', r'^import Minilib\.Grind$')
S['bn_choose'] = ('Binomial', r'^def choose : Nat → Nat → Nat$',
                  r'^  \| n \+ 1, k \+ 1 => choose n k \+ choose n \(k \+ 1\)$')
S['bn_choose_symm'] = ('Binomial', r'^theorem choose_symm', '@decl')
S['bn_nsmul'] = ('Binomial', r'^def nsmul \(m : Nat\) \(x : R\) : R :=$',
                 r'^  \| m \+ 1 => nsmul m x \+ x$')
S['bn_sumRange'] = ('Binomial', r'^def sumRange \(f : Nat → R\) : Nat → R$',
                    r'^  \| n \+ 1 => sumRange f n \+ f n$')
S['bn_sumRange_add'] = ('Binomial', r'^theorem sumRange_add', '@decl')
S['bn_geom_sum'] = ('Binomial', r'^theorem geom_sum', '@decl')
S['bn_term'] = ('Binomial', r'^def term \(a b : R\) \(n k : Nat\) : R :=', '@decl')
S['bn_binomial'] = ('Binomial', r'^theorem binomial \(a b : R\) \(n : Nat\) : npow \(a \+ b\) n = sumRange \(term a b n\) \(n \+ 1\) := by$', '@decl')
S['bn_sum_choose'] = ('Binomial', r'^theorem sum_choose', '@decl')
S['bn_succ_mul_choose'] = ('Binomial', r'^theorem succ_mul_choose', '@decl')
S['bn_sum_nsmul_term'] = ('Binomial', r'^theorem sum_nsmul_term', '@decl')
S['bn_sum_nsmul2_term'] = ('Binomial', r'^theorem sum_nsmul2_term', '@decl')

# -------------------------------------------------------- BernoulliProc
S['bp_file_head'] = ('BernoulliProc', r'^/-$', r'^import Minilib\.MeasureExamples$')
S['bp_determined'] = ('BernoulliProc', r'^def Determined', '@decl')
S['bp_bernoulliproc'] = ('BernoulliProc', r'^structure BernoulliProc \{M : SigmaAlgebra α\} \(m : FiniteMeasure M\) where$',
                         r'^  indep : ∀ n E, M\.meas E → Determined A n E → m\.μ \(E ∩ A n\) = m\.μ E \* p$')
S['bp_cnt'] = ('BernoulliProc', r'^noncomputable def cnt', '@decl')
S['bp_sev'] = ('BernoulliProc', r'^def Sev \(n k : Nat\) : Set α :=', '@decl')
S['bp_sev_succ_succ'] = ('BernoulliProc', r'^theorem Sev_succ_succ', '@decl')
S['bp_indep_diff'] = ('BernoulliProc', r'^theorem indep_diff', '@decl')
S['bp_prob_sev'] = ('BernoulliProc', r'^theorem prob_Sev', '@decl')

# ---------------------------------------------------- BernoulliMoments
S['bm_P'] = ('BernoulliMoments', r'^noncomputable def P \(n k : Nat\) : Real :=', '@decl')
S['bm_P_succ_zero'] = ('BernoulliMoments', r'^theorem P_succ_zero', '@decl')
S['bm_P_succ_succ'] = ('BernoulliMoments', r'^theorem P_succ_succ', '@decl')
S['bm_E'] = ('BernoulliMoments', r'^noncomputable def E \(n : Nat\) \(g : Nat → Real\) : Real :=', '@decl')
S['bm_E_succ'] = ('BernoulliMoments', r'^theorem E_succ', '@decl')
S['bm_E_add'] = ('BernoulliMoments', r'^theorem E_add', '@decl')
S['bm_E_smul'] = ('BernoulliMoments', r'^theorem E_smul', '@decl')
S['bm_E_one'] = ('BernoulliMoments', r'^theorem E_one', '@decl')
S['bm_E_const'] = ('BernoulliMoments', r'^theorem E_const', '@decl')
S['bm_E_dev'] = ('BernoulliMoments', r'^theorem E_dev :', '@decl')
S['bm_E_dev_sq'] = ('BernoulliMoments', r'^theorem E_dev_sq :', '@decl')
S['bm_p_nonneg'] = ('BernoulliMoments', r'^theorem p_nonneg', '@decl')
S['bm_p_le_one'] = ('BernoulliMoments', r'^theorem p_le_one', '@decl')
S['bm_dev'] = ('BernoulliMoments', r'^noncomputable def dev \(n k : Nat\) : Real :=', '@decl')
S['bm_E_dev4_succ'] = ('BernoulliMoments', r'^theorem E_dev4_succ', '@decl')
S['bm_E_dev4_le'] = ('BernoulliMoments', r'^theorem E_dev4_le :', '@decl')

# ---------------------------------------------------- BernoulliMarkov
S['b4_Ev'] = ('BernoulliMarkov', r'^def Ev \(n : Nat\) \(c : Nat → Prop\) : Set α :=', '@decl')
S['b4_Ev_meas'] = ('BernoulliMarkov', r'^theorem Ev_meas', '@decl')
S['b4_prob_Ev'] = ('BernoulliMarkov', r'^theorem prob_Ev ', '@decl')
S['b4_E_mono'] = ('BernoulliMarkov', r'^theorem E_mono', '@decl')
S['b4_markov4'] = ('BernoulliMarkov', r'^theorem markov4', '@decl')

# ------------------------------------------------------------- CLTPrep
S['cp_file_head'] = ('CLTPrep', r'^/-$', r'^import Minilib\.DoubleSeries$')
S['cp_phi'] = ('CLTPrep', r'^noncomputable def phi \(x : Real\) : Real :=', '@decl')
S['cp_phi_pos'] = ('CLTPrep', r'^theorem phi_pos', '@decl')
S['cp_binom_eq_phi'] = ('CLTPrep', r'^theorem binom_eq_phi', '@decl')
S['cp_lattice_block'] = ('CLTPrep', r'^theorem lattice_block', '@decl')
S['cp_indicator_sum'] = ('CLTPrep', r'^theorem indicator_sum', '@decl')

# ----------------------------------------------------------------- CLT
S['cl_file_head'] = ('CLT', r'^/-$', r'^import Minilib\.BernoulliMarkov$')
S['cl_xnk'] = ('CLT', r'^noncomputable def xnk', '@decl')
S['cl_phi_continuous'] = ('CLT', r'^theorem phi_continuous', '@decl')
S['cl_binomP_pos'] = ('CLT', r'^theorem binomP_pos', '@decl')
S['cl_clt_at'] = ('CLT', r'^theorem clt_at ', '@decl')
S['cl_clt'] = ('CLT', r'^theorem clt \(hp : 0 < B\.p\) \(hq : 0 < 1 - B\.p\) \{a b : Real\} \(hab : a < b\) :$',
               r'^  exact final_eps key \(by rw \[CommRing\.mul_comm ρ, CommRing\.mul_comm ρ\]; exact this\) hρΦ hε2e i4 hε$')

# ---------------------------------------------------------- RandomWalk
S['rw_file_head'] = ('RandomWalk', r'^/-$', r'^import Minilib\.BernoulliMoments$')
S['rw_X'] = ('RandomWalk', r'^noncomputable def X \(k : Nat\) \(x : α\) : Real :=', '@decl')
S['rw_S'] = ('RandomWalk', r'^noncomputable def S \(n : Nat\) \(x : α\) : Real :=', '@decl')
S['rw_X_sq'] = ('RandomWalk', r'^theorem X_sq', '@decl')
S['rw_S_eq'] = ('RandomWalk', r'^theorem S_eq', '@decl')
S['rw_discrete_ito'] = ('RandomWalk', r'^theorem discrete_ito', '@decl')
S['rw_martingale_increment'] = ('RandomWalk', r'^theorem martingale_increment', '@decl')
S['rw_E_S_sq'] = ('RandomWalk', r'^theorem E_S_sq', '@decl')

# ------------------------------------------------------ LebesgueMeasure
S['lm_file_head'] = ('LebesgueMeasure', r'^/-$', r'^import Minilib\.CaraTheorem$')
S['lm_Iic'] = ('LebesgueMeasure', r'^def Iic \(c : Real\) : Set Real :=', '@decl')
S['lm_isCara_Iic'] = ('LebesgueMeasure', r'^theorem isCara_Iic', '@decl')
S['lm_Ioc'] = ('LebesgueMeasure', r'^def Ioc \(p q : Real\) : Set Real :=', '@decl')
S['lm_isCara_Ioc'] = ('LebesgueMeasure', r'^theorem isCara_Ioc', '@decl')
S['lm_lebesgue'] = ('LebesgueMeasure', r'^noncomputable def lebesgue', '@decl')
S['lm_lebesgue_Ioc'] = ('LebesgueMeasure', r'^theorem lebesgue_Ioc', '@decl')
S['lm_lebesgue_isProb'] = ('LebesgueMeasure', r'^theorem lebesgue_isProb', '@decl')
