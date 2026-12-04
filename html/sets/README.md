# 集合論：從集合代數到 Cantor 定理

一本**以數學為主體**的集合論教科書；每個定理旁邊附上**同一件事的 Lean 形式化版本**，
收合在 `<details>` 裡，讀者點開才看見。

## 目錄

| 章 | 主題 | 對應的 Lean 模組 |
|---|---|---|
| 01 | 集合的語言 | `Set`（外延性、基本運算、包含關係） |
| 02 | 集合代數 | `Set`（De Morgan、兩種分配律、排中律） |
| 03 | 像與原像 | `Set`（`image`、`preimage` 及其運算律） |
| 04 | 單射、滿射、雙射 | `Function`（合成、反函數） |
| 05 | 鴿籠原理 | `Finite`（`pigeonhole`、`pigeonhole_nat`） |
| 06 | Knaster–Tarski 不動點定理 | `SetTheory`（`lfp`、`lfp_fixed`） |
| 07 | Schröder–Bernstein 定理 | `SetTheory`（`sbMap`、`schroeder_bernstein`） |
| 08 | 可數性 | `SetTheory`（`Countable`、`countable_iUnion`） |
| 09 | Cantor 配對函數 | `SetTheory`（`pair`、`pair_bijective`） |
| 10 | Cantor 定理 | `Function`（`cantor`）、`SetTheory`（`not_countable_set_nat`） |
| 11 | 結語：集合論的地圖 | —— |

整個集合論層**零公理**；唯一的例外是「可數個可數集的併仍可數」，
它實質上用到了**選擇公理**（Lean 核心庫的 `Classical.choice`）。

## 檔案結構

```
html/sets/
├── build.py          ← 組裝腳本（呼叫共用的 tools/bookkit.py）
├── snippets.py       ← Lean 片段索引表（108 個片段）
├── src/
│   ├── index.html    ← 首頁樣板
│   └── ch01.html …   ← 各章內容（HTML 片段 + {{lean:key|標籤}} 佔位）
├── index.html        ← 產物：首頁
└── ch01.html … ch11.html  ← 產物：各章
```

## 重新產生

```bash
cd html/sets
python3 build.py          # 產生全部章節 + 首頁
python3 build.py ch07     # 只重產第 7 章（Schröder–Bernstein）
```

共用的工具在 repo 根目錄的 `tools/`（`leanhl.py`、`bookkit.py`），
樣式與互動在 `html/common.css`、`html/common.js`。
