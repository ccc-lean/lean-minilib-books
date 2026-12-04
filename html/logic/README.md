# 邏輯：從命題到形式化

一本**以數學為主體**的邏輯教科書；每個定理旁邊附上**同一件事的 Lean 形式化版本**，
收合在 `<details>` 裡，讀者點開才看見。

## 目錄

| 章 | 主題 | 對應的 Lean 定理 |
|---|---|---|
| 01 | 命題與邏輯語言 | `axiom em`（唯一的公理） |
| 02 | 否定與反證法 | `by_contra`、`dne`、`not_not` |
| 03 | 蘊含 | `imp_refl`、`imp_trans`、`contraposition`、`not_imp` |
| 04 | 合取與析取 | `and_comm/assoc`、`or_comm/assoc`、`demorgan_or/and`、分配律 |
| 05 | 量詞 | `forall_and_distrib`、`exists_or_distrib`、`not_forall` |
| 06 | 自然數與歸納法 | `succ_ne_zero`、`peano_induction` |
| 07 | Russell 悖論 | `russell`、`Set.ext` |
| 08 | 結語：幾張地圖 | —— |

整本書建立在 `Minilib/Logic.lean` 上：那個檔案 181 行，**只有一條公理**
（排中律 `em`），其餘全部是定理。

## 檔案結構

```
html/logic/
├── build.py          ← 組裝腳本（呼叫共用的 tools/bookkit.py）
├── snippets.py       ← Lean 片段索引表
├── src/
│   ├── index.html    ← 首頁樣板
│   └── ch01.html …   ← 各章內容（HTML 片段 + {{lean:key|標籤}} 佔位）
├── index.html        ← 產物：首頁
└── ch01.html … ch08.html  ← 產物：各章
```

## 重新產生

```bash
cd html/logic
python3 build.py          # 產生全部章節 + 首頁
python3 build.py ch07     # 只重產第 7 章
```

共用的工具在 repo 根目錄的 `tools/`（`leanhl.py`、`bookkit.py`），
樣式與互動在 `html/common.css`、`html/common.js`。
