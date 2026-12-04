#!/usr/bin/env python3
"""《線性代數：從矩陣到特徵值》——組裝腳本。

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

TITLE = '線性代數：從矩陣到特徵值'
SUBTITLE = '一本以數學為主體、Lean 形式化為參照的教科書'

CHAPTERS = [
    ('ch01', '線性代數的語言', '向量、矩陣、有限和、逐項驗證的策略'),
    ('ch02', '矩陣的代數律', '結合律、分配律、單位元、轉置'),
    ('ch03', '追蹤', '對角線之和、循環性、不依賴基底的不變量'),
    ('ch04', '行列式：Laplace 展開', '子式、逐列線性、三角矩陣、det I = 1'),
    ('ch05', '行列式的多線性與交錯性', '兩列相同為零、交換變號、列運算不變'),
    ('ch06', '唯一性定理與乘法性', '多線性交錯函數的唯一性、det(AB) = det A det B'),
    ('ch07', '任意列展開與伴隨矩陣', 'Laplace 展開推廣、A·adj A = det(A) I'),
    ('ch08', '逆矩陣與 Cramer 法則', '反矩陣公式、可逆判準、Cramer 法則'),
    ('ch09', '內積空間', 'Cauchy–Schwarz、平行四邊形律、Bessel 不等式'),
    ('ch10', '歐氏範數', '內積與範數、三角不等式'),
    ('ch11', '特徵多項式', '形式冪級數、截斷求值、χ_A(λ) = det(λI − A)、首一性'),
    ('ch12', 'Cayley–Hamilton 定理與特徵值', '逐係數比較與伸縮和、複方陣必有特徵值'),
    ('ch13', '向量微積分', '偏導數、梯度、散度、旋度、Schwarz 定理'),
    ('ch14', '結語：線性代數的地圖', '唯一性這條主線、依賴總表、本庫的取捨'),
]

SIBLINGS = [
    ('calculus', '微積分：從直覺到形式化', '../calculus/index.html'),
    ('logic', '邏輯：從命題到形式化', '../logic/index.html'),
    ('algebra', '代數學：從運算律到群論', '../algebra/index.html'),
    ('geometry', '幾何學：從座標到定理', '../geometry/index.html'),
    ('probstat', '機率統計：從公理到中央極限定理', '../probstat/index.html'),
]

BOOK = Book(
    key='linalg',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    siblings=SIBLINGS,
    desc='線性代數：矩陣、行列式、唯一性定理與 Cayley–Hamilton',
)

if __name__ == '__main__':
    run(BOOK)
