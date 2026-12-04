# Set.md — `Minilib.Set` 謂詞式集合解說與數學證明對照

本文件解說 `Minilib.Set` 模組的 Lean 4 實作，並將核心集合定義、外延性、代數恆等式、補集律與映像／原像性質與標準 TeX 數學證明進行對照。

---

## 1. 核心設計與依賴總覽

在 `Minilib.Set` 中，集合以謂詞表示：`abbrev Set (α : Type u) := α → Prop`。元素 $`a \in s`$ 在定義上等價於命題 $`s\ a`$ 成立；集合相等則透過函式外延性（ `funext` ）與命題外延性（ `propext` ）化約為逐點邏輯等價（ `∀ a, a ∈ s ↔ a ∈ t` ）。本層無新增公理，僅在涉及補集排中性質（如 $`s \cup s^c = \text{univ}`$ ）時使用 `Minilib.Logic` 的 `em`。

```mermaid
flowchart TD
    LOGIC["Minilib.Logic (em)"] --> COMPL_EM["union_compl / eq_union_diff / union_diff_self / compl_compl"]

    PRED["Set α := α → Prop"] --> EXT["ext (funext + propext)"]
    PRED --> OPS["∅, univ, ∪, ∩, compl, \, singleton, image, preimage"]

    EXT --> ALG["冪等 / 單位 / 吸收 / 交換 / 結合 / 分配"]
    EXT --> DEM["compl_inter / compl_union / compl_empty / compl_univ"]
    EXT --> MAP["image_union / preimage_*"]

```

---

## 2. 基本運算與集合外延性

### 2.1 集合建構與成員關係

| 運算／記號 | Lean 定義 | TeX 集合論定義 |
| --- | --- | --- |
| 屬於 $`a \in s`$ \vert{} `s a` \vert{} $`a \in s \iff s(a)`$ \vert{} \vert{} 子集 $`s \subseteq t`$ \vert{} `∀ ⦃a⦄, a ∈ s → a ∈ t` \vert{} $`s \subseteq t \iff \forall a,\ (a \in s \to a \in t)`$ \vert{} \vert{} 空集 $`\emptyset`$ \vert{} `fun _ => False` \vert{} $`\emptyset = \{ a \mid \bot \}$ |  |  |
| 全集 `univ` | `fun _ => True` | $`U = \{ a \mid \top \}$ |
| 聯集 $`s \cup t`$ | `fun a => a ∈ s ∨ a ∈ t` | $`s \cup t = \{ a \mid a \in s \lor a \in t \}$ |
| 交集 $`s \cap t`$ \vert{} `fun a => a ∈ s ∧ a ∈ t` \vert{} $`s \cap t = \{ a \mid a \in s \land a \in t \}$ |  |  |
| 補集 `compl s` | `fun a => ¬ a ∈ s` | $`s^c = \{ a \mid a \notin s \}$ |
| 差集 $`s \setminus t`$ \vert{} `fun a => a ∈ s ∧ ¬ a ∈ t` \vert{} $`s \setminus t = \{ a \mid a \in s \land a \notin t \}$ |  |  |
| 單元集 | `fun x => x = a` | $`\{a\} = \{ x \mid x = a \}$ |
| 映像 `image f s` | `fun b => ∃ a, a ∈ s ∧ f a = b` | $`f(s) = \{ b \mid \exists a \in s,\ f(a) = b \}$ |
| 原像 `preimage f t` | `fun a => f a ∈ t` | $`f^{-1}(t) = \{ a \mid f(a) \in t \}$ |

### 2.2 外延性與子集反對稱

* **Lean 實作（ `ext` 與 `subset_antisymm` ）**：
```lean
theorem ext {s t : Set α} (h : ∀ a, a ∈ s ↔ a ∈ t) : s = t := by
  apply funext
  intro a
  exact propext (h a)

theorem subset_antisymm {s t : Set α} (h1 : s ⊆ t) (h2 : t ⊆ s) : s = t :=
  ext fun _a => ⟨fun h => h1 h, fun h => h2 h⟩

```


* **TeX 數學證明**：
* **外延性**：若對所有 $`a`$ 皆有 $`a \in s \iff a \in t`$ ，即 $`s(a)`$ 與 $`t(a)`$ 邏輯等價，由命題外延性得 $`s(a) = t(a)`$ ，再由函式外延性得 $`s = t`$ 。
* **反對稱性**：若 $`s \subseteq t`$ 且 $`t \subseteq s`$ ，則對任意 $`a`$ ， $`a \in s \to a \in t`$ 且 $`a \in t \to a \in s`$ ，即 $`a \in s \iff a \in t`$ ；由外延性得 $`s = t`$ 。



---

## 3. 集合代數恆等式

### 3.1 冪等、單位、吸收、交換、結合與分配律

| 定理名稱 | 集合恆等式 | Lean 證明要點 | TeX 數學證明 |
| --- | --- | --- | --- |
| `inter_self` | $`s \cap s = s`$ | 外延性 + 投影 `h.left` 與 `⟨h, h⟩` | $`a \in s \cap s \iff a \in s \land a \in s \iff a \in s`$ 。 |
| `union_self` | $`s \cup s = s`$ | 外延性 + `Or.elim id id` | $`a \in s \cup s \iff a \in s \lor a \in s \iff a \in s`$ 。 |
| `inter_univ` | $`s \cap U = s`$ | 外延性 + `trivial` | 因 $`a \in U`$ 恆真， $`a \in s \land \top \iff a \in s`$ 。 |
| `inter_empty` | $`s \cap \emptyset = \emptyset`$ | 外延性 + `not_mem_empty` 與 `absurd` | $`a \in \emptyset`$ 恆假，故 $`a \in s \land \bot`$ 恆假。 |
| `union_empty` | $`s \cup \emptyset = s`$ | 外延性 + 消去空集分支 | $`a \in s \lor \bot \iff a \in s`$ 。 |
| `diff_self` | $`s \setminus s = \emptyset`$ | `h.right h.left` 導出矛盾 | 若 $`a \in s \land a \notin s`$ 則矛盾，故 $`s \setminus s = \emptyset`$ 。 |
| `union_inter_self` | $`s \cup (s \cap t) = s`$ | 外延性 + 取 `hst.left` | 若 $`a \in s`$ 或 $`a \in s \land a \in t`$ ，皆有 $`a \in s`$ ；反之由左析取注入得證。 |
| `inter_union_self` | $`s \cap (s \cup t) = s`$ | 外延性 + `Or.inl` | 若 $`a \in s \cap (s \cup t)`$ 則 $`a \in s`$ ；若 $`a \in s`$ ，則 $`a \in s`$ 且 $`a \in s \lor a \in t`$ 。 |
| `inter_comm` / `union_comm` | $`s \cap t = t \cap s`$ 、 $`s \cup t = t \cup s`$ | 外延性 + 交換分量／ `Or.symm` | 交與聯皆繼承合取與析取的交換性。 |
| `inter_assoc` / `union_assoc` | $`(s \cap t) \cap u = s \cap (t \cap u)` 、 $`(s \cup t) \cup u = s \cup (t \cup u)` | 外延性 + 巢狀建構／ `cases` 分解 | 交與聯皆繼承合取與析取的結合性。 |
| `inter_distrib_left` | $`s \cap (t \cup u) = (s \cap t) \cup (s \cap u)`$ | 外延性 + 對 $`t \cup u`$ 分情況 | $`a \in s \land (a \in t \lor a \in u) \iff (a \in s \land a \in t) \lor (a \in s \land a \in u)`$ 。 |
| `union_distrib_left` | $`s \cup (t \cap u) = (s \cup t) \cap (s \cup u)`$ | 外延性 + 對聯交分支討論 | $`a \in s \lor (a \in t \land a \in u) \iff (a \in s \lor a \in t) \land (a \in s \lor a \in u)`$ 。 |
| `inter_distrib_right` / `union_distrib_right` | $`(t \cup u) \cap s = (t \cap s) \cup (u \cap s)` 、 $`(t \cap u) \cup s = (t \cup s) \cap (u \cup s)`$ | `rw` 套用交換律與左分配律 | 由交換律將右側化為左側分配律，再換回原順序。 |

---

## 4. 補集、德摩根律與差集分解

### 4.1 德摩根律與排中律相關定理

* **Lean 實作（ `compl_inter` 、 `union_compl` 與 `eq_union_diff` ）**：
```lean
theorem compl_inter (s t : Set α) : compl (s ∩ t) = compl s ∪ compl t := by
  refine ext fun a => ?_
  constructor
  · intro h
    cases em (a ∈ s) with
    | inl hs => exact Or.inr fun ht => h ⟨hs, ht⟩
    | inr hns => exact Or.inl hns
  · intro h hp
    cases h with
    | inl hns => exact hns hp.left
    | inr hnt => exact hnt hp.right

theorem union_compl (s : Set α) : s ∪ compl s = univ :=
  ext fun a => ⟨fun _h => trivial, fun _ => em (a ∈ s)⟩

theorem eq_union_diff {s t : Set α} (h : s ⊆ t) : t = s ∪ (t \ s) :=
  ext fun a =>
    ⟨fun ha => (em (a ∈ s)).elim Or.inl fun hns => Or.inr ⟨ha, hns⟩,
     fun hst => hst.elim (fun hs => h hs) fun hd => hd.left⟩

```


* **TeX 數學證明**：
* **`compl_inter`**（ $`(s \cap t)^c = s^c \cup t^c`$ ）：設 $`a \notin s \cap t`$ 。由排中律，若 $`a \notin s`$ 則 $`a \in s^c`$ ；若 $`a \in s`$ 且 $`a \in t`$ 則 $`a \in s \cap t`$ 矛盾，故 $`a \notin t`$ 即 $`a \in t^c`$ 。反之，若 $`a \in s^c \cup t^c`$ 且 $`a \in s \cap t`$ ，在 $`a \in s^c`$ 或 $`a \in t^c`$ 任一情況下皆與 $`a \in s`$ 或 $`a \in t`$ 矛盾，故 $`a \notin s \cap t`$ 。
* **`compl_union`**（ $`(s \cup t)^c = s^c \cap t^c`$ ）：若 $`a \notin s \cup t`$ ，則 $`a \notin s`$ 且 $`a \notin t`$ （否則可得 $`a \in s \cup t`$ 矛盾）；反之，若 $`a \in s^c \cap t^c`$ 且 $`a \in s \cup t`$ ，對 $`a \in s`$ 與 $`a \in t`$ 分情況皆矛盾。
* **`union_compl`**（ $`s \cup s^c = U`$ ）：對任意 $`a`$ ，由排中律得 $`a \in s \lor a \notin s`$ ，即 $`a \in s \cup s^c`$ ，且恆屬於全集 $`U`$ 。
* **`eq_union_diff`**（ $`s \subseteq t \implies t = s \cup (t \setminus s)`$ ）：若 $`a \in t`$ ，由排中律得 $`a \in s`$ 或 $`a \notin s`$ ；若 $`a \notin s`$ ，結合 $`a \in t`$ 即得 $`a \in t \setminus s`$ 。反之，若 $`a \in s`$ 則由 $`s \subseteq t`$ 得 $`a \in t`$ ；若 $`a \in t \setminus s`$ 則直接得 $`a \in t`$ 。
* **`union_diff_self`**（ $`s \cup (t \setminus s) = s \cup t`$ ）： $`(\Rightarrow)`$ 由 $`t \setminus s \subseteq t`$ 顯然成立； $`(\Leftarrow)`$ 若 $`a \in s \cup t`$ ，依排中律分 $`a \in s`$ 或 $`a \notin s`$ ，若 $`a \notin s`$ 則必有 $`a \in t`$ ，得 $`a \in t \setminus s`$ 。
* **`inter_compl_self`、`compl_compl`、`compl_empty`、`compl_univ**`： $`s \cap s^c = \emptyset`$ 直接由矛盾得證； $`(s^c)^c = s`$ 由排中律消去雙重否定； $`\emptyset^c = U`$ 與 $`U^c = \emptyset`$ 分別由 $`\neg\bot`$ 與 $`\neg\top`$ 成立。



---

## 5. 映像與原像性質

### 5.1 單調性與集合運算交換

* **Lean 實作（ `image_mono` 、 `image_union` 、 `preimage_union` 與 `preimage_mono` ）**：
```lean
theorem image_mono {f : α → β} {s t : Set α} (h : s ⊆ t) : image f s ⊆ image f t :=
  fun _b hb => Exists.elim hb fun a ha => ⟨a, h ha.left, ha.right⟩

theorem image_union (f : α → β) (s t : Set α) :
    image f (s ∪ t) = image f s ∪ image f t := by
  refine ext fun b => ?_
  constructor
  · intro h
    refine Exists.elim h fun a ha => ?_
    cases ha.left with
    | inl hs => exact Or.inl ⟨a, hs, ha.right⟩
    | inr ht => exact Or.inr ⟨a, ht, ha.right⟩
  · intro h
    cases h with
    | inl hx =>
      exact Exists.elim hx fun a ha => ⟨a, Or.inl ha.left, ha.right⟩
    | inr hx =>
      exact Exists.elim hx fun a ha => ⟨a, Or.inr ha.left, ha.right⟩

theorem preimage_union (f : α → β) (s t : Set β) :
    preimage f (s ∪ t) = preimage f s ∪ preimage f t := by
  refine ext fun a => ?_
  simp only [mem_preimage, mem_union]

theorem preimage_mono {f : α → β} {s t : Set β} (h : s ⊆ t) :
    preimage f s ⊆ preimage f t :=
  fun _a ha => h ha

```


* **TeX 數學證明**：
* **`image_mono`**：若 $`s \subseteq t`$ 且 $`b \in f(s)`$ ，則存在 $`a \in s`$ 使 $`f(a) = b`$ 。由 $`s \subseteq t`$ 得 $`a \in t`$ ，故 $`b \in f(t)`$ 。
* **`image_union`**： $`b \in f(s \cup t) \iff \exists a \in s \cup t,\ f(a) = b \iff (\exists a \in s,\ f(a) = b) \lor (\exists a \in t,\ f(a) = b) \iff b \in f(s) \cup f(t)`$ 。
* **`preimage_union`、`preimage_inter`、`preimage_compl**`：原像直接由謂詞代入定義展開：
* $`a \in f^{-1}(s \cup t) \iff f(a) \in s \cup t \iff f(a) \in s \lor f(a) \in t \iff a \in f^{-1}(s) \cup f^{-1}(t)`$ 。
* $`a \in f^{-1}(s \cap t) \iff f(a) \in s \cap t \iff f(a) \in s \land f(a) \in t \iff a \in f^{-1}(s) \cap f^{-1}(t)`$ 。
* $`a \in f^{-1}(t^c) \iff f(a) \notin t \iff a \notin f^{-1}(t) \iff a \in (f^{-1}(t))^c`$ 。


* **`preimage_mono`**：若 $`s \subseteq t`$ 且 $`a \in f^{-1}(s)`$ ，則 $`f(a) \in s \implies f(a) \in t \implies a \in f^{-1}(t)`$ 。