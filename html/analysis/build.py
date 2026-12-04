#!/usr/bin/env python3
"""《分析學：從極限到逼近定理》——組裝腳本。

用法：
    python3 build.py            # 產生全部章節 + 首頁
    python3 build.py ch07       # 只重產第 7 章
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'tools'))

from bookkit import Book, run
from snippets import S as SNIPPETS

TITLE = '分析學：從極限到逼近定理'
SUBTITLE = '一本以數學為主體、Lean 形式化為參照的教科書'

CHAPTERS = [
    ('ch01', '距離空間與 ε–δ 極限', '距離空間、極限定義與運算律、唯一性、夾擠定理'),
    ('ch02', '導數', '差商、導數運算律、鏈式法則、可導⇒連續、Fermat 引理'),
    ('ch03', '連續性', '連續的定義、局部有界、「縫隙」引理'),
    ('ch04', '極值定理與中間值定理', '區間歸納原理、連續⇒有界、EVT、IVT'),
    ('ch05', 'Rolle 定理與均值定理', 'Rolle、MVT、導數符號決定單調、f′≡0⇒常數'),
    ('ch06', 'Cauchy 均值定理與 L\u2032H\u00f4pital', "Cauchy MVT、L'Hôpital 法則、二階 Taylor"),
    ('ch07', '拓撲：開集與閉集', '開集、閉集、連續的拓撲刻劃、一般拓撲空間'),
    ('ch08', '緊緻性與 Heine–Borel', '度量空間、序列緊緻、Heine–Borel、閉區間緊緻'),
    ('ch09', '級數', '部分和、收斂判別法、Cauchy–Schwarz、指數函數、幾何級數'),
    ('ch10', '一致收斂', '一致收斂、一致極限連續、M 判別法、逐項積分與微分、冪級數'),
    ('ch11', 'Taylor 定理與逼近定理', 'Taylor 多項式、Lagrange 餘項、Weierstrass 逼近'),
    ('ch12', '結語：分析學的地圖', '三條主線、依賴總表、本庫的取捨'),
]

SIBLINGS = [
    ('calculus', '微積分：從直覺到形式化', '../calculus/index.html'),
    ('logic', '邏輯：從命題到形式化', '../logic/index.html'),
    ('algebra', '代數學：從運算律到群論', '../algebra/index.html'),
    ('geometry', '幾何學：從座標到定理', '../geometry/index.html'),
    ('probstat', '機率統計：從公理到中央極限定理', '../probstat/index.html'),
    ('linalg', '線性代數：從矩陣到特徵值', '../linalg/index.html'),
    ('measure', '測度論：從外測度到 Lebesgue 測度', '../measure/index.html'),
    ('sets', '集合論：從集合代數到 Cantor 定理', '../sets/index.html'),
]

BOOK = Book(
    key='analysis',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    siblings=SIBLINGS,
    desc='分析學：ε–δ 極限、極值定理、一致收斂與逼近定理',
)

if __name__ == '__main__':
    run(BOOK)
