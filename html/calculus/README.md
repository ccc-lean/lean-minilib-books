# 微積分：從直覺到形式化

一本**以數學為主體**的微積分教科書；每個定理旁邊附上**同一件事的 Lean 形式化版本**，
收合在 `<details>` 裡，讀者點開才看見。

## 目錄

| 章 | 主題 | 對應的 Lean 模組 |
|---|---|---|
| 01 | 導論：微積分在問什麼 | `Calculus`（匯入檔） |
| 02 | 實數：微積分的舞台 | `Real` |
| 03 | 極限：ε-δ 的嚴格定義 | `Limits` |
| 04 | 連續性 | `Limits` |
| 05 | 導數：差商與極限 | `Limits`、`RealAnalysis` |
| 06 | 中值定理 | `Limits`、`RealAnalysis` |
| 07 | 極值、介值與 Darboux | `RealAnalysis` |
| 08 | 級數 | `Series` |
| 09 | 超越函數：exp、log、sin、cos | `Series`、`Exp`、`Log`、`Trig` |
| 10 | 黎曼積分 | `Integral` |
| 11 | Taylor 定理與 L'Hôpital 法則 | `RealAnalysis`、`TaylorN` |
| 12 | 多元微積與學習地圖 | `FDeriv` |

## 檔案結構

```
html/calculus/
├── build.py          ← 組裝腳本（呼叫共用的 tools/bookkit.py）
├── snippets.py       ← Lean 片段索引表
├── src/
│   ├── index.html    ← 首頁樣板
│   └── ch01.html …   ← 各章內容（HTML 片段 + {{lean:key|標籤}} 佔位）
├── index.html        ← 產物：首頁
└── ch01.html … ch12.html  ← 產物：各章
```

## 重新產生

```bash
cd html/calculus
python3 build.py          # 產生全部章節 + 首頁
python3 build.py ch06     # 只重產第 6 章
```

共用的工具在 repo 根目錄的 `tools/`（`leanhl.py`、`bookkit.py`），
樣式與互動在 `html/common.css`、`html/common.js`。

## 設計要點

* **數學優先**：正文只有數學（KaTeX 公式、定義、定理、證明的想法）。
  沒有 Lean 語法教學，也不要求讀者會寫 Lean。
* **Lean 逐字取自原始碼**：`snippets.py` 用「起點 regex → 終點 regex」的錨點
  從 `/Users/Shared/ccc/project/lean-minilib-1.165/Minilib/*.lean` 抽取，
  **不可能與原檔不一致**；原始碼插入或刪除行時不必重算行號。
* **點選才對照**：每個 Lean 區塊都是 `<details class="lean">`，預設收合；
  右上角有「展開／收合本章 Lean 程式碼」的一鍵切換。
* **由淺入深**：第 1～3 章幾乎不需背景；真正的難點（極值定理、Taylor）
  都留到後面，並且先給直覺再給形式。
