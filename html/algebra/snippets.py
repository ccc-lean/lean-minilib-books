#!/usr/bin/env python3
"""《代數學：從運算律到群論》的 Lean 片段索引表。

格式：(模組, 起點 regex, 終點 regex, [選項])。
起點 regex 必須在模組中唯一命中；終點取從起點往後第一個命中的行。
"""

S = {}

# ------------------------------------------------------------------ 第 1 章
S['alg_npow'] = ('Algebra', r'^def npow \{R : Type\}', r'^  \| n \+ 1 => npow a n \* a$')
S['alg_monoid'] = ('Algebra', r'^class Monoid \(G : Type\) extends Mul G where',
                   r'^  mul_one : ∀ a : G, a \* one = a$')
S['alg_group'] = ('Algebra', r'^class Group \(G : Type\) extends Monoid G where',
                  r'^  mul_left_inv : ∀ a : G, inv a \* a = one$')
S['alg_ring'] = ('Algebra', r'^class Ring \(R : Type\) extends Zero R, One R, Add R, Mul R, Neg R where',
                 r'^  zero_ne_one : \(0 : R\) ≠ 1$')
S['alg_commring'] = ('Algebra', r'^class CommRing \(R : Type\) extends Ring R where',
                     r'^  mul_comm : ∀ a b : R, a \* b = b \* a$')
S['alg_field'] = ('Algebra', r'^class Field \(F : Type\) extends CommRing F where',
                  r'^  mul_inv_cancel : ∀ a : F, a ≠ 0 → a \* inv a = 1$')
S['alg_file_head'] = ('Algebra', r'^/-! ## 字面值 -/$', r'^/-! ## 自然數冪 -/$')

# ------------------------------------------------------------------ 第 2 章
S['alg_pow_add'] = ('Algebra', r'^theorem pow_add \(a : G\)', r'@next')
S['alg_one_unique'] = ('Algebra', r'^theorem one_unique \(e : G\)', r'@next')
S['alg_mul_left_cancel'] = ('Algebra', r'^theorem mul_left_cancel \(a x y : G\)', r'^    _ = y := one_mul y$')
S['alg_inv_unique'] = ('Algebra', r'^theorem inv_unique \{a b c : G\}', r'@next')
S['alg_inv_inv'] = ('Algebra', r'^theorem inv_inv \(a : G\)', r'@next')

# ------------------------------------------------------------------ 第 3 章
S['alg_sub_eq_add_neg'] = ('Algebra', r'^theorem sub_eq_add_neg \(a b : R\)', r'^theorem sub_eq_add_neg \(a b : R\) : a - b = a \+ -b := rfl$')
S['alg_add_right_neg'] = ('Algebra', r'^theorem add_right_neg \(a : R\)', r'^theorem add_right_neg \(a : R\) : a \+ -a = 0 := by rw \[add_comm, add_left_neg\]$')
S['alg_neg_unique'] = ('Algebra', r'^theorem neg_unique \{a b : R\}', r'^theorem neg_unique \{a b : R\} \(h : b \+ a = 0\) : b = -a :=')
S['alg_neg_neg'] = ('Algebra', r'^theorem neg_neg \(a : R\)', r'^theorem neg_neg \(a : R\) : - -a = a :=')
S['alg_neg_add'] = ('Algebra', r'^theorem neg_add \(a b : R\)', r'@next')
S['alg_sub_add_cancel'] = ('Algebra', r'^theorem add_sub_cancel \(a b : R\)', r'@next')
S['alg_sub_eq_zero'] = ('Algebra', r'^theorem sub_eq_zero \{a b : R\}', r'@next')

# ------------------------------------------------------------------ 第 4 章
S['alg_sq_add'] = ('Algebra', r'^theorem sq_add \(a b : R\)', r'@next')
S['alg_mul_sub_mul_add'] = ('Algebra', r'^theorem mul_sub_mul_add \(a b : R\)', r'@next')
S['alg_ring_ac'] = ('Algebra', r'^/-- `ring_ac`：交換環上的', r'^    CommRing\.mul_comm, CommRing\.mul_left_comm\]\)\)')
S['alg_add_add_swap'] = ('Algebra', r'^theorem add_add_swap \(a b c d : R\)', r'@next')

# ------------------------------------------------------------------ 第 5 章
S['alg_inv_mul_cancel'] = ('Algebra', r'^theorem inv_mul_cancel \(a : F\)', r'^theorem inv_mul_cancel \(a : F\) \(ha : a ≠ 0\) : inv a \* a = 1 := by')
S['alg_mul_eq_zero'] = ('Algebra', r'^theorem mul_eq_zero \(a b : F\)', r'^theorem mul_eq_zero \(a b : F\) \(h : a \* b = 0\) : a = 0 ∨ b = 0 := by')
S['alg_div'] = ('Algebra', r'^/-- 除法。 -/$', r'^theorem div_eq_mul_inv \(a b : F\) : a / b = a \* inv b := rfl$', {'trim': False})
S['alg_complete_square'] = ('Algebra', r'^theorem complete_square \{t : F\}', r'@next')
S['alg_quadratic'] = ('Algebra', r'^theorem quadratic_eq_zero_iff \{t a b c s x : F\}', r'@next')
S['alg_vieta'] = ('Algebra', r'^theorem vieta \{t a b c d : F\}', r'@next')
S['alg_quadratic_factor'] = ('Algebra', r'^theorem quadratic_factor \{t a b c d : F\}', r'@next')
S['sqrt_quadratic_formula'] = ('Sqrt', r'^theorem quadratic_formula \{a b c x : Real\}', r'@next')

# ------------------------------------------------------------------ 第 6 章
S['ghom_ishom'] = ('GroupHom', r'^def IsHom \(f : G → H\)', r'^def IsHom \(f : G → H\) : Prop := ∀ a b, f \(a \* b\) = f a \* f b$')
S['ghom_hom_one'] = ('GroupHom', r'^theorem hom_one \{f : G → H\}', r'@next')
S['ghom_hom_inv'] = ('GroupHom', r'^theorem hom_inv \{f : G → H\}', r'@next')
S['ghom_issubgroup'] = ('GroupHom', r'^def IsSubgroup \(S : Set G\)', r'@next')
S['ghom_ker'] = ('GroupHom', r'^def ker \(f : G → H\)', r'^def ker \(f : G → H\) : Set G := fun a => f a = one$')
S['ghom_range'] = ('GroupHom', r'^def range \(f : G → H\)', r'^def range \(f : G → H\) : Set H := fun b => ∃ a, f a = b$')
S['ghom_ker_isSubgroup'] = ('GroupHom', r'^theorem ker_isSubgroup \{f : G → H\}', r'@next')
S['ghom_range_isSubgroup'] = ('GroupHom', r'^theorem range_isSubgroup \{f : G → H\}', r'@next')
S['ghom_injective_iff_ker'] = ('GroupHom', r'^theorem injective_iff_ker \{f : G → H\}', r'@next')

# ------------------------------------------------------------------ 第 7 章
S['fg_isenum'] = ('FiniteGroup', r'^def IsEnum \(elems : List G\)', r'^def IsEnum \(elems : List G\) : Prop := elems\.Nodup ∧ ∀ g, g ∈ elems$')
S['fg_coset'] = ('FiniteGroup', r'^def coset \(a : G\) \(H : Set G\)', r'^def coset \(a : G\) \(H : Set G\) : Set G := fun x => inv a \* x ∈ H$')
S['fg_card_split'] = ('FiniteGroup', r'^theorem card_split \(elems : List G\)', r'@next')
S['fg_lagrange'] = ('FiniteGroup', r'^theorem lagrange \{elems : List G\}', r'@next')
S['fg_subgroup_of_prime'] = ('FiniteGroup', r'^theorem subgroup_of_prime \{elems : List G\}', r'@next')

# ------------------------------------------------------------------ 第 8 章
S['qg_isnormal'] = ('QuotGroup', r'^def IsNormal \(N : Set G\)', r'^def IsNormal \(N : Set G\) : Prop := IsSubgroup N ∧ ∀ g n, n ∈ N → g \* n \* inv g ∈ N$')
S['qg_qg'] = ('QuotGroup', r'^def QG \(N : Set G\)', r'^def QG \(N : Set G\) \(hN : IsNormal N\) : Type := Quotient \(cosetRel N hN\)$')
S['qg_proj'] = ('QuotGroup', r'^def proj \(a : G\)', r'^def proj \(a : G\) : QG N hN := Quotient\.mk \(cosetRel N hN\) a$')
S['qg_ker_proj'] = ('QuotGroup', r'^theorem ker_proj \(a : G\)', r'@next')
S['qg_first_iso'] = ('QuotGroup', r'^theorem first_iso \{f : G → H\}', r'@next')

# ------------------------------------------------------------------ 第 9 章
S['rhom_isringhom'] = ('RingHom', r'^def IsRingHom \(f : R → S\)', r'@next')
S['rhom_ker'] = ('RingHom', r'^def ker \(f : R → S\)', r'^def ker \(f : R → S\) : Set R := fun a => f a = 0$')
S['rhom_isideal'] = ('RingHom', r'^def IsIdeal \(I : Set A\)', r'@next')
S['rhom_ker_isIdeal'] = ('RingHom', r'^theorem ker_isIdeal \{f : A → B\}', r'^theorem ker_isIdeal \{f : A → B\} \(hf : IsRingHom f\) : IsIdeal \(ker f\) := by')
S['rhom_span'] = ('RingHom', r'^def span \(a : A\)', r'^def span \(a : A\) : Set A := fun x => ∃ r, x = r \* a$')
S['rhom_ideal_eq_univ'] = ('RingHom', r'^theorem ideal_eq_univ \{I : Set A\}', r'@next')
S['rhom_field_ideal'] = ('RingHom', r'^theorem field_ideal \{I : Set F\}', r'@next')

# ----------------------------------------------------------------- 第 10 章
S['poly_defs'] = ('Polynomial', r'^def eval : Poly R → R → R', r'^def X : Poly R := \[0, 1\]$')
S['poly_mul'] = ('Polynomial', r'^def mul : Poly R → Poly R → Poly R', r'@next')
S['poly_eval_mul'] = ('Polynomial', r'^theorem eval_mul \(p q : Poly R\)', r'@next')
S['poly_factor_of_root'] = ('Polynomial', r'^theorem factor_of_root \{p : Poly R\}', r'@next')
S['poly_card_roots_le'] = ('Polynomial', r'^theorem card_roots_le \{F : Type\}', r'@next')
