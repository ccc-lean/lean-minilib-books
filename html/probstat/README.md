# 機率統計：從公理到中央極限定理

一本**以數學為主體**的機率統計教科書；每個定理旁邊附上**同一件事的 Lean 形式化版本**，
收合在 `<details>` 裡，讀者點開才看見。

## 目錄

| 章 | 主題 | 對應的 Lean 模組 |
|---|---|---|
| 01 | 機率是什麼：公理化 | `Prob`（`ProbSpace` 的五條公理） |
| 02 | 機率的運算律 | `Prob`（補集、單調、容斥、Boole 不等式） |
| 03 | 條件機率與 Bayes 定理 | `Prob`（`p_cond`、`bayes`、`p_total`） |
| 04 | 獨立性 | `Prob`（`Independent` 與補集封閉） |
| 05 | 有限資料的統計 | `Stats`（總和、平均、變異數、Var = E[X²] − E[X]²） |
| 06 | 測度與可數可加性 | `Measure`（`FiniteMeasure`、`add_disjoint`） |
| 07 | 均勻模型 | `DiscreteProb`（`uniformProbSpace`、n-ary 全機率） |
| 08 | 期望值與不等式 | `DiscreteProb`（期望值線性、Markov、Chebyshev） |
| 09 | 二項式定理與二項分布 | `Binomial`、`DiscreteProb`（E=np、Var=np(1−p)） |
| 10 | 弱大數法則 | `DiscreteProb`（`weak_lln`、`weak_lln_tendsTo`） |
| 11 | Bernoulli 過程與中央極限定理 | `BernoulliProc`、`BernoulliMoments`、`BernoulliMarkov`、`CLT` |
| 12 | 隨機漫步與 Lebesgue 測度 | `RandomWalk`（離散 Itô、鞅）、`LebesgueMeasure` |
| 13 | 結語：機率論的地圖 | —— |

整個機率統計層**只有 `Prob` 這一層有公理**（五條），其餘全是推論。
第 7 章給出公理的**一個具體模型**（均勻分佈），證明它們不是矛盾的。

## 檔案結構

```
html/probstat/
├── build.py          ← 組裝腳本（呼叫共用的 tools/bookkit.py）
├── snippets.py       ← Lean 片段索引表（145 個片段）
├── src/
│   ├── index.html    ← 首頁樣板
│   └── ch01.html …   ← 各章內容（HTML 片段 + {{lean:key|標籤}} 佔位）
├── index.html        ← 產物：首頁
└── ch01.html … ch13.html  ← 產物：各章
```

## 重新產生

```bash
cd html/probstat
python3 build.py          # 產生全部章節 + 首頁
python3 build.py ch11     # 只重產第 11 章（中央極限定理）
```

共用的工具在 repo 根目錄的 `tools/`（`leanhl.py`、`bookkit.py`），
樣式與互動在 `html/common.css`、`html/common.js`。
