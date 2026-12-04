#!/usr/bin/env python3
"""《從測度到頻譜：泛函分析、希爾伯特空間與傅立葉理論導論》——組裝腳本。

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

TITLE = '從測度到頻譜：泛函分析、希爾伯特空間與傅立葉理論導論'
SUBTITLE = '一本以數學為主體、Lean 形式化為參照的教科書'

CHAPTERS = [
    ('ch01', '從有限到無限', '有限維的免費午餐為何失效、逐點 vs 均勻收斂、黎曼積分的極限難題'),
    ('ch02', 'σ-代數與測度空間', '可測集合族、測度的三條公理、Carathéodory 判準與 Lebesgue 測度'),
    ('ch03', '可測函數與 Lebesgue 積分', '分層和定義的積分、兩個必備不等式、$L^p$ 空間的誕生'),
    ('ch04', '賦範空間與 Banach 空間', '範數、Cauchy 數列與完備性、無限維的奇異幾何'),
    ('ch05', '線性泛函與對偶空間', '有界線性算子、算子範數、對偶空間 $X^*$ 與 Riesz 表示定理'),
    ('ch06', '有界線性算子與三大定理', 'Baire 範疇、一致有界、開映射與閉圖、Banach 不動點'),
    ('ch07', '內積空間與希爾伯特空間', '內積、Cauchy–Schwarz 與平行四邊形法則、$L^2$ 為何與眾不同'),
    ('ch08', '正交性、投影與 Parseval', '正交投影定理、Riesz 表示定理、Bessel 不等式與能量守恆'),
    ('ch09', '希爾伯特空間上的算子', '伴隨、自伴與酉、緊算子與譜、最佳逼近'),
    ('ch10', '傅立葉級數', '三角函數系的正交性、傅立葉係數即投影、吉布斯現象'),
    ('ch11', '傅立葉轉換與分布', '複指數、傅立葉轉換、Plancherel 定理、狄拉克 $\\delta$'),
    ('ch12', '現代科學中的泛函與頻譜', '變分法與弱解、量子力學的數學語言、濾波與小波'),
    ('appA', '集合論與點集拓撲', '集合代數、開閉集、連續性與緊緻性的速查'),
    ('appB', '函數空間對照表', '$C[a,b]$、$\\ell^p$、$L^p$、$H^k$ 的比較'),
    ('appC', '習題提示與解答', '各章習題、解答提示與四個動手做挑戰'),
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
    ('analysis', '分析學：從極限到逼近定理', '../analysis/index.html'),
]

BOOK = Book(
    key='funcana',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    siblings=SIBLINGS,
    desc='泛函分析、希爾伯特空間與傅立葉理論：從測度到頻譜的一條完整主線',
)
BOOK.nch_label = '12 章 + 3 附錄'

if __name__ == '__main__':
    run(BOOK)
