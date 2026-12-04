# 測度論：從外測度到 Lebesgue 測度

一本**以數學為主體**的測度論教科書；每個定理旁邊附上**同一件事的 Lean 形式化版本**，
收合在 `<details>` 裡，讀者點開才看見。

## 目錄

| 章 | 主題 | 對應的 Lean 模組 |
|---|---|---|
| 01 | σ-代數 | `SigmaAlgebra`（可數聯集／交集、封閉性） |
| 02 | 測度 | `Measure`（可數可加、有限可加、單調、差集） |
| 03 | 測度的連續性 | `MeasureCont`（由下／上連續、可數次可加） |
| 04 | 測度的例子 | `MeasureExamples`（Dirac 測度、和與倍數、機率測度） |
| 05 | 外測度 | `OuterMeasure`（所有集合上的上界、次可加） |
| 06 | Carathéodory 可測集 | `Caratheodory`（判準、封閉性、`add_inter`） |
| 07 | Carathéodory 定理 | `CaraTheorem`（關鍵估計、可數可加、`caraSigma`） |
| 08 | Lebesgue 外測度 | `LebesgueOuter`（區間覆蓋、下確界、可逼近性） |
| 09 | 區間的長度 | `IntervalLength`（有限覆蓋不等式、`lebOuter_Icc`） |
| 10 | Lebesgue 測度 | `LebesgueMeasure`（`isCara_Iic`、`lebesgue_Ioc`） |
| 11 | 可測函數 | `MeasClosure`（加法／取負／上確界可測） |
| 12 | 結語：測度論的地圖 | —— |

整個測度論層**零公理**：連「哪些集合可測」都是**推導**出來的
（Carathéodory 定理），而不是外加的公理。

## 檔案結構

```
html/measure/
├── build.py          ← 組裝腳本（呼叫共用的 tools/bookkit.py）
├── snippets.py       ← Lean 片段索引表（123 個片段）
├── src/
│   ├── index.html    ← 首頁樣板
│   └── ch01.html …   ← 各章內容（HTML 片段 + {{lean:key|標籤}} 佔位）
├── index.html        ← 產物：首頁
└── ch01.html … ch12.html  ← 產物：各章
```

## 重新產生

```bash
cd html/measure
python3 build.py          # 產生全部章節 + 首頁
python3 build.py ch07     # 只重產第 7 章（Carathéodory 定理）
```

共用的工具在 repo 根目錄的 `tools/`（`leanhl.py`、`bookkit.py`），
樣式與互動在 `html/common.css`、`html/common.js`。
