# 線性代數：從矩陣到特徵值

一本**以數學為主體**的線性代數教科書；每個定理旁邊附上**同一件事的 Lean 形式化版本**，
收合在 `<details>` 裡，讀者點開才看見。

## 目錄

| 章 | 主題 | 對應的 Lean 模組 |
|---|---|---|
| 01 | 線性代數的語言 | `Matrix`（`sumFin`、`Mat`、四個運算） |
| 02 | 矩陣的代數律 | `Matrix`（結合、分配、單位元、轉置） |
| 03 | 追蹤 | `Matrix`（`trace`、`trace_mul_comm`） |
| 04 | 行列式：Laplace 展開 | `Det`（`det`、`minor`、逐列線性、三角矩陣） |
| 05 | 行列式的多線性與交錯性 | `Det`（`det_eq_zero_of_rows_eq`、`det_swapRows`） |
| 06 | 唯一性定理與乘法性 | `DetMul`（`eq_det_mul_one`、`det_mul`） |
| 07 | 任意列展開與伴隨矩陣 | `Adjugate`（`det_laplace_row`、`mul_adj`） |
| 08 | 逆矩陣與 Cramer 法則 | `Adjugate`（`mul_inv`）、`Matrix`（`cramer2`） |
| 09 | 內積空間 | `InnerProduct`（Cauchy–Schwarz、Bessel） |
| 10 | 歐氏範數 | `VectorNorm`（三角不等式） |
| 11 | 特徵多項式 | `CharPoly`（`ev_charPoly`、`charPoly_monic`） |
| 12 | Cayley–Hamilton 定理與特徵值 | `CayleyHamilton`、`Eigen` |
| 13 | 向量微積分 | `VectorCalculus`（梯度、散度、旋度、Schwarz 定理） |
| 14 | 結語：線性代數的地圖 | —— |

整個線性代數層**零公理**，而且在**任意交換環**上成立——所以所有證明都避開除法
（例如交錯性用「配對消去」而不是「$2S=0\Rightarrow S=0$」）。
唯一的例外是**代數基本定理**（用來保證特徵值存在）。

## 檔案結構

```
html/linalg/
├── build.py          ← 組裝腳本（呼叫共用的 tools/bookkit.py）
├── snippets.py       ← Lean 片段索引表（173 個片段）
├── src/
│   ├── index.html    ← 首頁樣板
│   └── ch01.html …   ← 各章內容（HTML 片段 + {{lean:key|標籤}} 佔位）
├── index.html        ← 產物：首頁
└── ch01.html … ch14.html  ← 產物：各章
```

## 重新產生

```bash
cd html/linalg
python3 build.py          # 產生全部章節 + 首頁
python3 build.py ch06     # 只重產第 6 章（唯一性定理）
```

共用的工具在 repo 根目錄的 `tools/`（`leanhl.py`、`bookkit.py`），
樣式與互動在 `html/common.css`、`html/common.js`。
