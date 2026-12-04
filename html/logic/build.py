#!/usr/bin/env python3
"""《邏輯：從命題到形式化》——組裝腳本。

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

TITLE = '邏輯：從命題到形式化'
SUBTITLE = '一本以數學為主體、Lean 形式化為參照的教科書'

CHAPTERS = [
    ('ch01', '命題與邏輯語言', '什麼是命題、真值表、唯一的公理'),
    ('ch02', '否定與反證法', '排中律、反證法、雙重否定、直覺主義'),
    ('ch03', '蘊含', '真值條件、傳遞、逆否命題、等價形式總表'),
    ('ch04', '合取與析取', '交換律、結合律、德摩根律、分配律'),
    ('ch05', '量詞', '全稱與存在、量詞的交換、對偶原理'),
    ('ch06', '自然數與歸納法', 'Peano 公理、歸納法原理與直覺'),
    ('ch07', 'Russell 悖論', '集合論的危機、理解公理與 ZF 的修補'),
    ('ch08', '結語：幾張地圖', '幾種邏輯、形式的極限、學習地圖'),
]

SIBLINGS = [
    ('calculus', '微積分：從直覺到形式化', '../calculus/index.html'),
]

BOOK = Book(
    key='logic',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    siblings=SIBLINGS,
    desc='邏輯：以數學為主體、Lean 形式化為參照的教科書',
)

if __name__ == '__main__':
    run(BOOK)
