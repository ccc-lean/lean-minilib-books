#!/usr/bin/env python3
"""《代數學：從運算律到群論》——組裝腳本。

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

TITLE = '代數學：從運算律到群論'
SUBTITLE = '一本以數學為主體、Lean 形式化為參照的教科書'

CHAPTERS = [
    ('ch01', '代數結構：把運算當資料', '幺半群、群、環、域的階層與 Lean 的 class 設計'),
    ('ch02', '幺半群與群：冪與反元素', '自然數冪、消去律、單位元與反元素的唯一性'),
    ('ch03', '環：加法、減法與負元', '減法是定義出來的、負元唯一、分配律的後果'),
    ('ch04', '交換環：平方差與正規化', '平方差公式、ring_ac：把等式正規化'),
    ('ch05', '域：反元素、除法與二次方程', '零因子、配方、求根公式、Vieta 公式'),
    ('ch06', '群同態：核、像與單射', '同態、核與像、單射等價於核平凡、子群'),
    ('ch07', '有限群與 Lagrange 定理', '陪集、分割定理、|H| 整除 |G|'),
    ('ch08', '正規子群與商群', '商群、第一同型定理'),
    ('ch09', '環同態與理想', '環同態、理想、域上只有平凡理想'),
    ('ch10', '多項式與因式定理', '多項式的表示、求值、因式定理、根數上界'),
    ('ch11', '結語：代數的地圖', '三條貫穿的線索、學習地圖'),
]

SIBLINGS = [
    ('calculus', '微積分：從直覺到形式化', '../calculus/index.html'),
    ('logic', '邏輯：從命題到形式化', '../logic/index.html'),
]

BOOK = Book(
    key='algebra',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    siblings=SIBLINGS,
    desc='代數學：以數學為主體、Lean 形式化為參照的教科書',
)

if __name__ == '__main__':
    run(BOOK)
