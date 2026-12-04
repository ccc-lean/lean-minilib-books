# lean-minilib-books

Books for [lean-minilib](https://github.com/lean-minilib).

## 電子書（`html/`）

線上閱讀： https://ccc-lean.github.io/lean-minilib-books/html/

總目錄：[`html/index.html`](html/index.html)

| 書 | 說明 |
|---|---|
| [`html/calculus/`](html/calculus/) | 《微積分：從直覺到形式化》12 章 |
| [`html/logic/`](html/logic/) | 《邏輯：從命題到形式化》8 章 |
| [`html/algebra/`](html/algebra/) | 《代數學：從運算律到群論》11 章 |
| [`html/geometry/`](html/geometry/) | 《幾何學：從座標到定理》11 章 |
| [`html/probstat/`](html/probstat/) | 《機率統計：從公理到中央極限定理》13 章 |
| [`html/linalg/`](html/linalg/) | 《線性代數：從矩陣到特徵值》14 章 |
| [`html/measure/`](html/measure/) | 《測度論：從外測度到 Lebesgue 測度》12 章 |
| [`html/sets/`](html/sets/) | 《集合論：從集合代數到 Cantor 定理》11 章 |
| [`html/analysis/`](html/analysis/) | 《分析學：從極限到逼近定理》12 章 |
| [`html/funcana/`](html/funcana/) | 《從測度到頻譜：泛函分析、希爾伯特空間與傅立葉理論導論》12 章 + 3 附錄 |
| [`html/minilib/`](html/minilib/) | 《Minilib 互動式逐行註解數學書》（舊版，自帶資源） |

這些書的共同特點：**以數學為主體**，Lean 形式化版本收合在 `<details>` 裡，
讀者點開才看見。共用的樣式與互動在 `html/common.css`、`html/common.js`。

## 共用工具（`tools/`）

| 檔案 | 用途 |
|---|---|
| `tools/leanhl.py` | 從 Lean 原始碼逐字抽出片段 + 語法上色 |
| `tools/bookkit.py` | 電子書組裝引擎（版面、目錄、Lean 區塊嵌入） |
| `tools/build_all.py` | 產生 `html/index.html`（書籍總目錄） |

新增一本書：見 [`html/README.md`](html/README.md)。

## 文件（`md/`）

`md/minilib-tutorial.md`、`md/minilib/`、`md/QA/`。
