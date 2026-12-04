# html/ — 電子書

這個目錄底下是本專案的**所有電子書**，以及它們共用的資產。

```
html/
├── index.html        ← **書籍總目錄**（由 tools/build_all.py 產生）
├── common.css        ← 共用樣式（所有新書共用）
├── common.js         ← 共用互動：KaTeX 算繪、目錄、深色模式、Lean 區塊展開／收合
├── calculus/         ← 《微積分：從直覺到形式化》12 章
├── logic/            ← 《邏輯：從命題到形式化》8 章
├── algebra/          ← 《代數學：從運算律到群論》11 章
├── geometry/         ← 《幾何學：從座標到定理》11 章
├── probstat/         ← 《機率統計：從公理到中央極限定理》13 章
├── linalg/           ← 《線性代數：從矩陣到特徵值》14 章
├── measure/          ← 《測度論：從外測度到 Lebesgue 測度》12 章
├── sets/             ← 《集合論：從集合代數到 Cantor 定理》11 章
├── analysis/         ← 《分析學：從極限到逼近定理》12 章
├── funcana/          ← 《從測度到頻譜：泛函分析、希爾伯特空間與傅立葉理論導論》12 章 + 3 附錄
└── minilib/          ← 舊版《Minilib 互動式逐行註解數學書》（自帶資源，不受本層影響）
```

## 共用工具（在 repo 根目錄的 `tools/`）

| 檔案 | 用途 |
|---|---|
| `tools/leanhl.py` | 從 Lean 原始碼**逐字**抽出片段 + 語法上色 |
| `tools/bookkit.py` | 電子書組裝引擎（版面、目錄、章節導覽、Lean 區塊嵌入） |
| `tools/build_all.py` | 產生 `html/index.html`（書籍總目錄）；`--all` 可順便重建所有書 |

## 一本書長什麼樣

每本書是一個獨立的資料夾，結構完全一致：

```
<book>/
├── build.py        ← 組裝腳本：定義書名、章節表、片段表，呼叫 bookkit
├── snippets.py     ← Lean 片段索引表：(模組, 起點 regex, 終點 regex)
├── src/
│   ├── index.html  ← 首頁樣板（用 __CARDS__ 等佔位符）
│   └── ch01.html … ← 各章內容片段（純 HTML + {{lean:key|標籤}} 佔位）
├── index.html      ← 產物
└── ch01.html …     ← 產物
```

## 重新產生

```bash
cd html/calculus && python3 build.py          # 全部章節 + 首頁
cd html/calculus && python3 build.py ch06     # 只重產第 6 章
python3 tools/leanhl.py calculus logic        # 自我測試：印出所有 Lean 片段
python3 tools/build_all.py                    # 產生 html/index.html（總目錄）
python3 tools/build_all.py --all              # 重建所有書 + 總目錄
```

## 三個設計約定

1. **數學優先**：正文只有數學（KaTeX 公式、定義／定理／例子的分色框）。
   沒有 Lean 語法教學，也不要求讀者會寫 Lean。
2. **點選才對照**：每個 Lean 區塊都是 `<details class="lean">`，**預設收合**；
   右上角有「展開／收合本章 Lean 程式碼」的一鍵切換。
3. **程式碼逐字取自原始碼**：`snippets.py` 用「起點 regex → 終點 regex」的錨點
   從 `lean-minilib-1.165/Minilib/*.lean` 抽取，**不可能與原檔不一致**；
   原始碼插入或刪除行時不必重算行號。

## 新增一本書

1. 建立 `html/<book>/`，內含 `build.py`、`snippets.py`、`src/`。
2. `build.py` 裡呼叫 `bookkit.Book(...)`，填入書名、章節表、片段表。
3. `src/chXX.html` 裡用 `{{lean:key|對照：某定理}}` 插入 Lean 片段。
4. 執行 `python3 build.py`。
