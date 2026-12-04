# 幾何學：從座標到定理

一本**以數學為主體**的幾何學教科書；每個定理旁邊附上**同一件事的 Lean 形式化版本**，
收合在 `<details>` 裡，讀者點開才看見。

## 目錄

| 章 | 主題 | 對應的 Lean 模組 |
|---|---|---|
| 01 | 幾何的兩種語言 | `Geometry`（檔頭與依賴） |
| 02 | 點與向量 | `Geometry`（`dot`、`cross`、`collinear`） |
| 03 | 距離與三角不等式 | `Geometry`（`distSq`、`dist`、三角不等式） |
| 04 | 共線 | `Geometry`（外積為零的判準） |
| 05 | 垂直與畢氏定理 | `Geometry`（畢氏定理、逆定理、平行四邊形定理） |
| 06 | 餘弦定理 | `Geometry`（向量形式的餘弦定理） |
| 07 | 縮放與相似 | `Geometry`（`scale` 與不變性） |
| 08 | 中點與外心 | `Geometry`（阿波羅尼斯定理、Cramer 公式證外心存在） |
| 09 | 塔利斯定理與圓 | `Geometry`、`PlaneCurve`（弧長、圓的曲率） |
| 10 | 曲率 | `PlaneCurve`、`CurveRigid`（旋轉不變性） |
| 11 | 結語：幾何的地圖 | —— |

整個幾何層**零公理**：所有結論都從實數的代數性質推出來。
本庫**不用角度**——用內積表示垂直、用外積表示共線，於是整層可以只靠實數代數建立。

## 檔案結構

```
html/geometry/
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
cd html/geometry
python3 build.py          # 產生全部章節 + 首頁
python3 build.py ch07     # 只重產第 7 章
```

共用的工具在 repo 根目錄的 `tools/`（`leanhl.py`、`bookkit.py`），
樣式與互動在 `html/common.css`、`html/common.js`。
