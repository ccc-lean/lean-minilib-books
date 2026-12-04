#!/usr/bin/env python3
"""《機率統計：從公理到中央極限定理》——組裝腳本。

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

TITLE = '機率統計：從公理到中央極限定理'
SUBTITLE = '一本以數學為主體、Lean 形式化為參照的教科書'

CHAPTERS = [
    ('ch01', '機率是什麼：公理化', '樣本空間與事件、Kolmogorov 三公理、整層的地圖'),
    ('ch02', '機率的運算律', '補集公式、單調性、容斥公式、Boole 不等式'),
    ('ch03', '條件機率與 Bayes 定理', '條件機率、Bayes 定理、全機率公式'),
    ('ch04', '獨立性', '獨立的定義、對補集封閉、獨立 ⟺ 條件機率不變'),
    ('ch05', '有限資料的統計', '總和、平均數、變異數、Var = E[X²] − E[X]²'),
    ('ch06', '測度與可數可加性', '有限測度、從可數可加推出有限可加、單調性'),
    ('ch07', '均勻模型', '公理的一個具體模型、n-ary 全機率公式'),
    ('ch08', '期望值與不等式', '期望值的線性性、Markov 不等式、Chebyshev 不等式'),
    ('ch09', '二項式定理與二項分布', '二項式定理、吸收恆等式、E[X]=np、Var=np(1−p)'),
    ('ch10', '弱大數法則', '偏差機率、有限形式與極限形式、夾擠'),
    ('ch11', 'Bernoulli 過程與中央極限定理', '獨立性、期望的遞迴、四階動差、CLT'),
    ('ch12', '隨機漫步與 Lebesgue 測度', '離散 Itô 公式、鞅性質、連續機率'),
    ('ch13', '結語：機率論的地圖', '三條貫穿的線索、依賴關係總表、極限與下一步'),
]

SIBLINGS = [
    ('calculus', '微積分：從直覺到形式化', '../calculus/index.html'),
    ('logic', '邏輯：從命題到形式化', '../logic/index.html'),
    ('algebra', '代數學：從運算律到群論', '../algebra/index.html'),
    ('geometry', '幾何學：從座標到定理', '../geometry/index.html'),
]

BOOK = Book(
    key='probstat',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    siblings=SIBLINGS,
    desc='機率統計：整個機率論只有五條公理，其餘全是推論',
)

if __name__ == '__main__':
    run(BOOK)
