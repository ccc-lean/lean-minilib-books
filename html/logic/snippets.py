#!/usr/bin/env python3
"""《邏輯：從命題到形式化》的 Lean 片段索引表。

格式：(模組, 起點 regex, 終點 regex, [選項])。
起點 regex 必須在模組中唯一命中；終點取從起點往後第一個命中的行。
"""

S = {}

# ------------------------------------------------------------------ 第 1 章
S['logic_em'] = ('Logic', r'^axiom em \(p : Prop\) : p ∨ ¬ p$', r'^axiom em \(p : Prop\) : p ∨ ¬ p$')
S['logic_file_head'] = ('Logic', r'^/-$', r'^axiom em \(p : Prop\) : p ∨ ¬ p$')

# ------------------------------------------------------------------ 第 2 章
S['logic_by_contra'] = ('Logic', r'^theorem by_contra \{p : Prop\}', r'^  \| inr hnp => exact absurd hnp h$')
S['logic_dne'] = ('Logic', r'^theorem dne \{p : Prop\}', r'^  exact fun hp => hn hp$')
S['logic_not_not'] = ('Logic', r'^theorem not_not \{p : Prop\}', r'^theorem not_not \{p : Prop\} : ¬ ¬ p ↔ p := ⟨dne, fun h hn => hn h⟩$')

# ------------------------------------------------------------------ 第 3 章
S['logic_imp_refl'] = ('Logic', r'^theorem imp_refl \(p : Prop\)', r'^theorem imp_refl \(p : Prop\) : p → p := id$')
S['logic_imp_trans'] = ('Logic', r'^theorem imp_trans \{p q r : Prop\}', r'^  fun hp => h2 \(h1 hp\)$')
S['logic_contraposition'] = ('Logic', r'^theorem contraposition \{p q : Prop\}', r'^  fun hnq hp => hnq \(h hp\)$')
S['logic_not_imp'] = ('Logic', r'^theorem not_imp \{p q : Prop\}', r'^   fun h hi => h\.right \(hi h\.left\)⟩$')
S['logic_not_false_iff_true'] = ('Logic', r'^theorem not_false_iff_true \{p : Prop\}', r'^  ⟨by_contra, fun hp hnp => absurd hp hnp⟩$')

# ------------------------------------------------------------------ 第 4 章
S['logic_and_comm'] = ('Logic', r'^theorem and_comm \{p q : Prop\}', r'^  ⟨fun h => ⟨h\.right, h\.left⟩, fun h => ⟨h\.right, h\.left⟩⟩$')
S['logic_and_assoc'] = ('Logic', r'^theorem and_assoc \{p q r : Prop\}', r'^   fun h => ⟨⟨h\.left, h\.right\.left⟩, h\.right\.right⟩⟩$')
S['logic_or_comm'] = ('Logic', r'^theorem or_comm \{p q : Prop\}', r'^  ⟨Or\.symm, Or\.symm⟩$')
S['logic_or_assoc'] = ('Logic', r'^theorem or_assoc \{p q r : Prop\}', r'^      \| inr hr => exact Or\.inr hr⟩$')
S['logic_demorgan_or'] = ('Logic', r'^theorem demorgan_or \{p q : Prop\}', r'^    \| inr hq => exact h\.right hq⟩$')
S['logic_demorgan_and'] = ('Logic', r'^theorem demorgan_and \{p q : Prop\}', r'^    \| inr hnq => exact hnq hpq\.right⟩$')
S['logic_and_or_distrib_left'] = ('Logic', r'^theorem and_or_distrib_left \{p q r : Prop\}', r'^      \(fun hpr => ⟨hpr\.left, Or\.inr hpr\.right⟩\)⟩$')
S['logic_or_and_distrib_left'] = ('Logic', r'^theorem or_and_distrib_left \{p q r : Prop\}', r'^    \(em p\)\.elim \(fun hp => Or\.inl hp\)$')

# ------------------------------------------------------------------ 第 5 章
S['logic_forall_and_distrib'] = ('Logic', r'^theorem forall_and_distrib', r'^   fun h x => ⟨h\.left x, h\.right x⟩⟩$')
S['logic_exists_or_distrib'] = ('Logic', r'^theorem exists_or_distrib', r'^    \| inr hx => exact Exists\.elim hx fun x hq => ⟨x, Or\.inr hq⟩⟩$')
S['logic_not_forall'] = ('Logic', r'^theorem not_forall', r'^   fun ⟨x, hnp⟩ hall => hnp \(hall x\)⟩$')

# ------------------------------------------------------------------ 第 6 章
S['logic_succ_ne_zero'] = ('Logic', r'^theorem succ_ne_zero \(n : Nat\)', r'^theorem succ_ne_zero \(n : Nat\) : n \+ 1 ≠ 0 := Nat\.succ_ne_zero n$')
S['logic_peano_induction'] = ('Logic', r'^theorem peano_induction', r'^    ∀ n, P n := Nat\.rec h0 hs$')

# ------------------------------------------------------------------ 第 7 章
S['logic_russell'] = ('Logic', r'^theorem russell \{α : Type\}', r'^  exact hn \(h\.mpr hn\)$')
S['set_ext'] = ('Set', r'^theorem ext \{s t : Set α\}', r'^theorem ext \{s t : Set α\} \(h : ∀ a, a ∈ s ↔ a ∈ t\) : s = t :=')
S['set_defs'] = ('Set', r'^instance : Membership α \(Set α\) where', r'^instance : Membership α \(Set α\) where')
