# 分析學：從極限到逼近定理

一本**以數學為主體**的分析學教科書；每個定理旁邊附上**同一件事的 Lean 形式化版本**，
收合在 `<details>` 裡，讀者點開才看見。

## 目錄

| 章 | 主題 | 對應的 Lean 模組 |
|---|---|---|
| 01 | 距離空間與 ε–δ 極限 | `Limits`（`TendsTo`、運算律、唯一性、夾擠） |
| 02 | 導數 | `Limits`（`HasDerivAt`、運算律、鏈式法則、Fermat 引理） |
| 03 | 連續性 | `Limits`（`ContinuousAt`、局部有界、縫隙引理） |
| 04 | 極值定理與中間值定理 | `RealAnalysis`（`EVT`、`IVT`、區間歸納原理） |
| 05 | Rolle 定理與均值定理 | `RealAnalysis`（`rolle`、`MVT`、單調性推論） |
| 06 | Cauchy 均值定理與 L'Hôpital | `RealAnalysis`（`cauchy_mvt`、`lhopital`、`taylor2`） |
| 07 | 拓撲：開集與閉集 | `Topology`、`GenTopology` |
| 08 | 緊緻性與 Heine–Borel | `Topology`、`MetricCompact`、`CompactInterval` |
| 09 | 級數 | `Series`（判別法、`exp`、幾何級數、初等求和） |
| 10 | 一致收斂 | `UniformLimit`、`TermwiseSeries`（M 判別法、逐項積分與微分、冪級數） |
| 11 | Taylor 定理與逼近定理 | `TaylorN`、`Weierstrass` |
| 12 | 結語：分析學的地圖 | —— |

本庫的分析層**只有一處需要完備性**（`RealAnalysis.lean` 的 EVT/IVT/MVT 那一層）；
極限定理、導數、連續性、級數判別法全部**零公理**。

## 檔案結構

```
html/analysis/
├── build.py          ← 組裝腳本（呼叫共用的 tools/bookkit.py）
├── snippets.py       ← Lean 片段索引表（161 個片段）
├── src/
│   ├── index.html    ← 首頁樣板
│   └── ch01.html …   ← 各章內容（HTML 片段 + {{lean:key|標籤}} 佔位）
├── index.html        ← 產物：首頁
└── ch01.html … ch12.html  ← 產物：各章
```

## 重新產生

```bash
cd html/analysis
python3 build.py          # 產生全部章節 + 首頁
python3 build.py ch04     # 只重產第 4 章（極值定理）
```

共用的工具在 repo 根目錄的 `tools/`（`leanhl.py`、`bookkit.py`），
樣式與互動在 `html/common.css`、`html/common.js`。
