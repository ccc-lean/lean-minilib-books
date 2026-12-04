#!/usr/bin/env python3
"""《微積分：從直覺到形式化》——組裝腳本。

用法：
    python3 build.py            # 產生全部章節 + 首頁
    python3 build.py ch06       # 只重產第 6 章
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), 'tools'))

from bookkit import Book, run
from snippets import S as SNIPPETS

TITLE = '微積分：從直覺到形式化'
SUBTITLE = '一本以數學為主體、Lean 形式化為參照的教科書'

CHAPTERS = [
    ('ch01', '導論：微積分在問什麼', '直覺、路線圖、Lean 的角色'),
    ('ch02', '實數：微積分的舞台', '公理化的實數、完備性、Archimedean 性質'),
    ('ch03', '極限：ε-δ 的嚴格定義', '函數極限、代數律、唯一性、夾擠定理'),
    ('ch04', '連續性', '連續的定義、可微蘊含連續'),
    ('ch05', '導數：差商與極限', '切線、導數運算律、鏈式法則'),
    ('ch06', '中值定理', 'Rolle 定理、Lagrange 均值定理、單調性'),
    ('ch07', '極值、介值與 Darboux', '極值定理、介值定理、導函數的介值性質'),
    ('ch08', '級數', '部分和、收斂、判別法、幾何級數、指數級數'),
    ('ch09', '超越函數：exp、log、sin、cos', '以級數與微分方程定義，並求導'),
    ('ch10', '黎曼積分', '分割、Riemann 和、積分的性質'),
    ('ch11', 'Taylor 定理與 L\'Hôpital 法則', '高階近似、餘項估計'),
    ('ch12', '多元微積與學習地圖', '偏導數、全微分、接下來往哪走'),
]

SIBLINGS = [
    ('logic', '邏輯：從命題到形式化', '../logic/index.html'),
    ('algebra', '代數學：從運算律到群論', '../algebra/index.html'),
]

BOOK = Book(
    key='calculus',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    siblings=SIBLINGS,
    desc='微積分：以數學為主體、Lean 形式化為參照的教科書',
)

if __name__ == '__main__':
    run(BOOK)
