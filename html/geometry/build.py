#!/usr/bin/env python3
"""《幾何學：從座標到定理》——組裝腳本。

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

TITLE = '幾何學：從座標到定理'
SUBTITLE = '一本以數學為主體、Lean 形式化為參照的教科書'

CHAPTERS = [
    ('ch01', '幾何的兩種語言', '綜合法與解析法、本庫的選擇、整層零公理'),
    ('ch02', '點與向量', '向量 = 兩點之差、內積與外積、兩者的分工'),
    ('ch03', '距離與三角不等式', '距離平方、真距離、度量與三角不等式'),
    ('ch04', '共線', '外積為零的判準、等價刻劃與退化情形'),
    ('ch05', '垂直與畢氏定理', '內積為零、畢氏定理與逆定理、平行四邊形定理'),
    ('ch06', '餘弦定理', '向量形式的餘弦定理、SSS 準則與三角形唯一性'),
    ('ch07', '縮放與相似', '縮放對內積與距離的影響、相似變換、不失一般性'),
    ('ch08', '中點與外心', '阿波羅尼斯定理、Cramer 公式證明外心存在'),
    ('ch09', '塔利斯定理與圓', '直徑所對圓周角為直角、弧長與圓的曲率'),
    ('ch10', '曲率', '曲率公式、圖形曲率、旋轉不變性'),
    ('ch11', '結語：幾何的地圖', '整體依賴關係、角度與代數的對照、學習地圖'),
]

SIBLINGS = [
    ('calculus', '微積分：從直覺到形式化', '../calculus/index.html'),
    ('logic', '邏輯：從命題到形式化', '../logic/index.html'),
    ('algebra', '代數學：從運算律到群論', '../algebra/index.html'),
]

BOOK = Book(
    key='geometry',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    siblings=SIBLINGS,
    desc='幾何學：把點變成實數對，用內積與外積取代角度',
)

if __name__ == '__main__':
    run(BOOK)
