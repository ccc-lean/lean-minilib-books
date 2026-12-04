# 代數學：從運算律到群論

一本**以數學為主體**的代數學教科書；每個定理旁邊附上**同一件事的 Lean 形式化版本**，
收合在 `<details>` 裡，讀者點開才看見。

## 目錄

| 章 | 主題 | 對應的 Lean 模組 |
|---|---|---|
| 01 | 代數結構：把運算當資料 | `Algebra`（`class ... extends` 的階層） |
| 02 | 幺半群與群：冪與反元素 | `Algebra` |
| 03 | 環：加法、減法與負元 | `Algebra` |
| 04 | 交換環：平方差與正規化 | `Algebra`（`ring_ac` tactic） |
| 05 | 域：反元素、除法與二次方程 | `Algebra`、`Sqrt`（求根公式、Vieta） |
| 06 | 群同態：核、像與單射 | `GroupHom` |
| 07 | 有限群與 Lagrange 定理 | `FiniteGroup` |
| 08 | 正規子群與商群 | `QuotGroup`（第一同型定理） |
| 09 | 環同態與理想 | `RingHom` |
| 10 | 多項式與因式定理 | `Polynomial` |
| 11 | 結語：代數的地圖 | —— |

整個代數層**零公理**：所有結構都由 `class ... extends` 堆起來，所有定理都是推導出來的。

## 檔案結構

```
html/algebra/
├── build.py          ← 組裝腳本（呼叫共用的 tools/bookkit.py）
├── snippets.py       ← Lean 片段索引表
├── src/
│   ├── index.html    ← 首頁樣板
│   └── ch01.html …   ← 各章內容（HTML 片段 + {{lean:key|標籤}} 佔位）
├── index.html        ← 產物：首頁
└── ch01.html … ch11.html  ← 產物：各章
```

## 重新產生

```bash
cd html/algebra
python3 build.py          # 產生全部章節 + 首頁
python3 build.py ch07     # 只重產第 7 章
```

共用的工具在 repo 根目錄的 `tools/`（`leanhl.py`、`bookkit.py`），
樣式與互動在 `html/common.css`、`html/common.js`。
