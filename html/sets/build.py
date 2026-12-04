#!/usr/bin/env python3
"""《集合論：從集合代數到 Cantor 定理》——組裝腳本。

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

TITLE = '集合論：從集合代數到 Cantor 定理'
SUBTITLE = '一本以數學為主體、Lean 形式化為參照的教科書'

CHAPTERS = [
    ('ch01', '集合的語言', '集合 = 帶參數的命題、外延性、五個基本運算、包含關係'),
    ('ch02', '集合代數', '冪等・交換・結合・吸收、兩種分配律、De Morgan、排中律'),
    ('ch03', '像與原像', '函數把集合往前推還是往回拉、原像保留所有運算'),
    ('ch04', '單射、滿射、雙射', '合成保持性質、反函數、雙射等於有反函數'),
    ('ch05', '鴿籠原理', '有限集合的計數約束、拿走最後一隻鴿子的技巧'),
    ('ch06', 'Knaster–Tarski 不動點定理', '單調映射、最小不動點、不動點的存在性'),
    ('ch07', 'Schröder–Bernstein 定理', '把存在雙射化成存在不動點'),
    ('ch08', '可數性', '可數的定義、乘積可數、可數個可數集的併'),
    ('ch09', 'Cantor 配對函數', '三角數、對角線編號、N×N ≅ N'),
    ('ch10', 'Cantor 定理', '對角線法、不可數性、停機問題的同一模式'),
    ('ch11', '結語：集合論的地圖', '三層主線、依賴總表、本庫的取捨'),
]

SIBLINGS = [
    ('calculus', '微積分：從直覺到形式化', '../calculus/index.html'),
    ('logic', '邏輯：從命題到形式化', '../logic/index.html'),
    ('algebra', '代數學：從運算律到群論', '../algebra/index.html'),
    ('geometry', '幾何學：從座標到定理', '../geometry/index.html'),
    ('probstat', '機率統計：從公理到中央極限定理', '../probstat/index.html'),
    ('linalg', '線性代數：從矩陣到特徵值', '../linalg/index.html'),
    ('measure', '測度論：從外測度到 Lebesgue 測度', '../measure/index.html'),
]

BOOK = Book(
    key='sets',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    siblings=SIBLINGS,
    desc='集合論：集合代數、Schröder–Bernstein 定理與 Cantor 定理',
)

if __name__ == '__main__':
    run(BOOK)
