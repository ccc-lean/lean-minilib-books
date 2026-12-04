# -*- coding: utf-8 -*-
"""《測度論：從外測度到 Lebesgue 測度》的 Lean 片段索引表。

格式：(模組, 起點 regex, 終點 regex[, opts])
  * 終點寫 '@decl' 表示取到下一個頂層宣告（或章節邊界）之前（含完整證明）。
  * opts 可傳 {'trim': False}、{'start_occ': n}。
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))), 'tools'))

S = {}

# ---------------------------------------------------------- SigmaAlgebra
S['sa_file_head'] = ('SigmaAlgebra', r'^/-$', r'^import Minilib\.Set$')
S['sa_iunion'] = ('SigmaAlgebra', r'^def iUnion \(A : Nat → Set α\) : Set α :=', '@decl')
S['sa_iinter'] = ('SigmaAlgebra', r'^def iInter \(A : Nat → Set α\) : Set α :=', '@decl')
S['sa_mem_iunion'] = ('SigmaAlgebra', r'^theorem mem_iUnion', '@decl')
S['sa_mem_iinter'] = ('SigmaAlgebra', r'^theorem mem_iInter', '@decl')
S['sa_subset_iunion'] = ('SigmaAlgebra', r'^theorem subset_iUnion', '@decl')
S['sa_sigmaalgebra'] = ('SigmaAlgebra', r'^structure SigmaAlgebra \(α : Type\) where$', '@decl')
S['sa_empty_meas'] = ('SigmaAlgebra', r'^theorem empty_meas', '@decl')
S['sa_union_meas'] = ('SigmaAlgebra', r'^theorem union_meas', '@decl')
S['sa_compl_compl_eq'] = ('SigmaAlgebra', r'^theorem compl_compl_eq', '@decl')
S['sa_inter_meas'] = ('SigmaAlgebra', r'^theorem inter_meas', '@decl')
S['sa_diff_meas'] = ('SigmaAlgebra', r'^theorem diff_meas', '@decl')
S['sa_iinter_meas'] = ('SigmaAlgebra', r'^theorem iInter_meas', '@decl')
S['sa_top'] = ('SigmaAlgebra', r'^def SigmaAlgebra\.top \(α : Type\) : SigmaAlgebra α where$', '@decl')

# ---------------------------------------------------------------- Measure
S['ms_file_head'] = ('Measure', r'^/-$', r'^import Minilib\.Series$')
S['ms_pairwise'] = ('Measure', r'^def Pairwise \(A : Nat → Set α\) : Prop :=', '@decl')
S['ms_finitemeasure'] = ('Measure', r'^structure FiniteMeasure \(M : SigmaAlgebra α\) where$', '@decl')
S['ms_pairseq'] = ('Measure', r'^def pairSeq \(s t : Set α\) : Nat → Set α :=', '@decl')
S['ms_eventually_const_hasSum'] = ('Measure', r'^theorem eventually_const_hasSum', '@decl')
S['ms_add_disjoint'] = ('Measure', r'^theorem add_disjoint', '@decl')
S['ms_union_diff_eq'] = ('Measure', r'^theorem union_diff_eq', '@decl')
S['ms_measure_diff'] = ('Measure', r'^theorem measure_diff', '@decl')
S['ms_mono'] = ('Measure', r'^theorem mono ', '@decl')
S['ms_le_univ'] = ('Measure', r'^theorem le_univ', '@decl')
S['ms_union_le'] = ('Measure', r'^theorem union_le', '@decl')

# ------------------------------------------------------------ MeasureCont
S['mc_file_head'] = ('MeasureCont', r'^/-$', r'^import Minilib\.Measure$')
S['mc_disjointed'] = ('MeasureCont', r'^def disjointed \(A : Nat → Set α\) : Nat → Set α$', '@decl')
S['mc_mono_of_succ'] = ('MeasureCont', r'^theorem mono_of_succ', '@decl')
S['mc_disjointed_subset'] = ('MeasureCont', r'^theorem disjointed_subset', '@decl')
S['mc_pairwise_disjointed'] = ('MeasureCont', r'^theorem pairwise_disjointed', '@decl')
S['mc_iunion_disjointed'] = ('MeasureCont', r'^theorem iUnion_disjointed', '@decl')
S['mc_disjointed_meas'] = ('MeasureCont', r'^theorem disjointed_meas', '@decl')
S['mc_partialsum_disjointed'] = ('MeasureCont', r'^theorem partialSum_disjointed', '@decl')
S['mc_tendsTo_mono'] = ('MeasureCont', r'^theorem tendsTo_mono ', '@decl')
S['mc_compl_iinter'] = ('MeasureCont', r'^theorem compl_iInter', '@decl')
S['mc_measure_compl'] = ('MeasureCont', r'^theorem measure_compl', '@decl')
S['mc_tendsTo_anti'] = ('MeasureCont', r'^theorem tendsTo_anti', '@decl')
S['mc_accum'] = ('MeasureCont', r'^def accum \(A : Nat → Set α\) : Nat → Set α$', '@decl')
S['mc_iunion_le'] = ('MeasureCont', r'^theorem iUnion_le ', '@decl')

# -------------------------------------------------------- MeasureExamples
S['me_file_head'] = ('MeasureExamples', r'^/-$', r'^import Minilib\.BorelCantelli$')
S['me_partialsum_indicator'] = ('MeasureExamples', r'^theorem partialSum_indicator', '@decl')
S['me_dirac'] = ('MeasureExamples', r'^noncomputable def dirac', '@decl')
S['me_add'] = ('MeasureExamples', r'^noncomputable def add \(m₁ m₂ : FiniteMeasure M\)', '@decl')
S['me_smul'] = ('MeasureExamples', r'^noncomputable def smul \(c : Real\) \(hc : 0 ≤ c\)', '@decl')
S['me_isprob'] = ('MeasureExamples', r'^def IsProb \(m : FiniteMeasure M\) : Prop :=', '@decl')
S['me_prob_compl'] = ('MeasureExamples', r'^theorem prob_compl', '@decl')
S['me_dirac_isprob'] = ('MeasureExamples', r'^theorem dirac_isProb', '@decl')

# ---------------------------------------------------------- OuterMeasure
S['om_file_head'] = ('OuterMeasure', r'^/-$', r'^import Minilib\.MeasureExamples$')
S['om_outermeasure'] = ('OuterMeasure', r'^structure OuterMeasure \(α : Type\) where$', '@decl')
S['om_nonneg'] = ('OuterMeasure', r'^theorem nonneg ', '@decl')
S['om_union_le'] = ('OuterMeasure', r'^theorem union_le ', '@decl')
S['om_toouter'] = ('OuterMeasure', r'^def FiniteMeasure\.toOuter', '@decl')

# --------------------------------------------------------- Caratheodory
S['ca_file_head'] = ('Caratheodory', r'^/-$', r'^import Minilib\.OuterMeasure$')
S['ca_iscara'] = ('Caratheodory', r'^def IsCara \(s : Set α\) : Prop :=', '@decl')
S['ca_inter_union_diff'] = ('Caratheodory', r'^theorem inter_union_diff', '@decl')
S['ca_iscara_of_le'] = ('Caratheodory', r'^theorem isCara_of_le', '@decl')
S['ca_iscara_empty'] = ('Caratheodory', r'^theorem isCara_empty', '@decl')
S['ca_iscara_compl'] = ('Caratheodory', r'^theorem isCara_compl', '@decl')
S['ca_iscara_univ'] = ('Caratheodory', r'^theorem isCara_univ', '@decl')
S['ca_iscara_union'] = ('Caratheodory', r'^theorem isCara_union', '@decl')
S['ca_iscara_inter'] = ('Caratheodory', r'^theorem isCara_inter', '@decl')
S['ca_iscara_diff'] = ('Caratheodory', r'^theorem isCara_diff', '@decl')
S['ca_add_inter'] = ('Caratheodory', r'^theorem add_inter', '@decl')

# ---------------------------------------------------------- CaraTheorem
S['ct_file_head'] = ('CaraTheorem', r'^/-$', r'^import Minilib\.MeasureCont$')
S['ct_finu'] = ('CaraTheorem', r'^def finU \(A : Nat → Set α\) : Nat → Set α$', '@decl')
S['ct_mem_finu'] = ('CaraTheorem', r'^theorem mem_finU ', '@decl')
S['ct_finu_subset_iunion'] = ('CaraTheorem', r'^theorem finU_subset_iUnion', '@decl')
S['ct_iscara_finu'] = ('CaraTheorem', r'^theorem isCara_finU', '@decl')
S['ct_measure_inter_finu'] = ('CaraTheorem', r'^theorem measure_inter_finU', '@decl')
S['ct_cara_key'] = ('CaraTheorem', r'^theorem cara_key', '@decl')
S['ct_iscara_iunion_pairwise'] = ('CaraTheorem', r'^theorem isCara_iUnion_pairwise', '@decl')
S['ct_iscara_iunion'] = ('CaraTheorem', r'^theorem isCara_iUnion ', '@decl')
S['ct_cara_countable_add'] = ('CaraTheorem', r'^theorem cara_countable_add', '@decl')
S['ct_carasigma'] = ('CaraTheorem', r'^def caraSigma : SigmaAlgebra α where$', '@decl')
S['ct_tomeasure'] = ('CaraTheorem', r'^def toMeasure : FiniteMeasure m\.caraSigma where$', '@decl')

# --------------------------------------------------------- LebesgueOuter
S['lo_file_head'] = ('LebesgueOuter', r'^/-$', r'^import Minilib\.OuterMeasure$')
S['lo_exists_glb'] = ('LebesgueOuter', r'^theorem exists_glb', '@decl')
S['lo_covers'] = ('LebesgueOuter', r'^def Covers \(a b : Nat → Real\) \(A : Set Real\) : Prop :=', '@decl')
S['lo_coversums'] = ('LebesgueOuter', r'^def coverSums \(A : Set Real\) : Set Real :=', '@decl')
S['lo_hassum_nonneg'] = ('LebesgueOuter', r'^theorem hasSum_nonneg', '@decl')
S['lo_coversums_nonempty'] = ('LebesgueOuter', r'^theorem coverSums_nonempty', '@decl')
S['lo_lebouter'] = ('LebesgueOuter', r'^noncomputable def lebOuter \(A : Set Real\) : Real :=', '@decl')
S['lo_lebouter_spec'] = ('LebesgueOuter', r'^theorem lebOuter_spec', '@decl')
S['lo_lebouter_nonneg'] = ('LebesgueOuter', r'^theorem lebOuter_nonneg', '@decl')
S['lo_lebouter_le'] = ('LebesgueOuter', r'^theorem lebOuter_le ', '@decl')
S['lo_exists_cover_lt'] = ('LebesgueOuter', r'^theorem exists_cover_lt', '@decl')
S['lo_lebouter_empty'] = ('LebesgueOuter', r'^theorem lebOuter_empty', '@decl')
S['lo_lebouter_mono'] = ('LebesgueOuter', r'^theorem lebOuter_mono', '@decl')
S['lo_exists_pos_weights'] = ('LebesgueOuter', r'^theorem exists_pos_weights', '@decl')
S['lo_lebouter_iunion_le'] = ('LebesgueOuter', r'^theorem lebOuter_iUnion_le', '@decl')
S['lo_leboutermeasure'] = ('LebesgueOuter', r'^noncomputable def lebOuterMeasure : OuterMeasure Real where$', '@decl')

# -------------------------------------------------------- IntervalLength
S['il_file_head'] = ('IntervalLength', r'^/-$', r'^import Minilib\.HeineBorelCover$')
S['il_removeat'] = ('IntervalLength', r'^def removeAt \{β : Type\} \(k : Nat\) \(f : Nat → β\)', '@decl')
S['il_partialsum_removeat'] = ('IntervalLength', r'^theorem partialSum_removeAt', '@decl')
S['il_finite_cover_length'] = ('IntervalLength', r'^theorem finite_cover_length :', '@decl')
S['il_le_of_forall_pos_le'] = ('IntervalLength', r'^theorem le_of_forall_pos_le ', '@decl')
S['il_icc'] = ('IntervalLength', r'^def Icc \(p q : Real\) : Set Real :=', '@decl')
S['il_single_cover'] = ('IntervalLength', r'^theorem single_cover', '@decl')
S['il_lebouter_icc'] = ('IntervalLength', r'^theorem lebOuter_Icc', '@decl')

# -------------------------------------------------------- LebesgueMeasure
S['lm_file_head'] = ('LebesgueMeasure', r'^/-$', r'^import Minilib\.CaraTheorem$')
S['lm_iic'] = ('LebesgueMeasure', r'^def Iic \(c : Real\) : Set Real :=', '@decl')
S['lm_split_length'] = ('LebesgueMeasure', r'^theorem split_length', '@decl')
S['lm_le_of_forall_pos_le2'] = ('LebesgueMeasure', r'^theorem le_of_forall_pos_le2', '@decl')
S['lm_exists_hassum_le'] = ('LebesgueMeasure', r'^theorem exists_hasSum_le', '@decl')
S['lm_iscara_iic'] = ('LebesgueMeasure', r'^theorem isCara_Iic', '@decl')
S['lm_ioc'] = ('LebesgueMeasure', r'^def Ioc \(p q : Real\) : Set Real :=', '@decl')
S['lm_iscara_ioc'] = ('LebesgueMeasure', r'^theorem isCara_Ioc', '@decl')
S['lm_lebesgue'] = ('LebesgueMeasure', r'^noncomputable def lebesgue : FiniteMeasure', '@decl')
S['lm_lebesgue_ioc'] = ('LebesgueMeasure', r'^theorem lebesgue_Ioc', '@decl')
S['lm_lebesgue_isprob'] = ('LebesgueMeasure', r'^theorem lebesgue_isProb', '@decl')

# ----------------------------------------------------------- MeasClosure
S['mc2_file_head'] = ('MeasClosure', r'^/-$', r'^import Minilib\.LebesgueAdd$')
S['mc2_qd'] = ('MeasClosure', r'^noncomputable def qd \(n k : Nat\) : Real :=', '@decl')
S['mc2_dense_q'] = ('MeasClosure', r'^theorem dense_q', '@decl')
S['mc2_meas_add'] = ('MeasClosure', r'^theorem meas_add', '@decl')
S['mc2_meas_ge'] = ('MeasClosure', r'^theorem meas_ge', '@decl')
S['mc2_meas_neg'] = ('MeasClosure', r'^theorem meas_neg', '@decl')
S['mc2_meas_sub'] = ('MeasClosure', r'^theorem meas_sub', '@decl')
S['mc2_meas_const'] = ('MeasClosure', r'^theorem meas_const', '@decl')
S['mc2_meas_smul'] = ('MeasClosure', r'^theorem meas_smul', '@decl')
S['mc2_meas_max'] = ('MeasClosure', r'^theorem meas_max', '@decl')
S['mc2_meas_abs'] = ('MeasClosure', r'^theorem meas_abs', '@decl')
S['mc2_supseq'] = ('MeasClosure', r'^noncomputable def supSeq', '@decl')
S['mc2_meas_sup'] = ('MeasClosure', r'^theorem meas_sup', '@decl')
