#!/usr/bin/env python3
"""《測度論：從外測度到 Lebesgue 測度》——組裝腳本。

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

TITLE = '測度論：從外測度到 Lebesgue 測度'
SUBTITLE = '一本以數學為主體、Lean 形式化為參照的教科書'

CHAPTERS = [
    ('ch01', 'σ-代數', '可數聯集與交集、σ-代數的定義與封閉性、兩個極端'),
    ('ch02', '測度', '三條公理、從可數可加推出有限可加、單調性與差集'),
    ('ch03', '測度的連續性', '由下連續、由上連續、可數次可加'),
    ('ch04', '測度的例子', 'Dirac 測度、測度的和與倍數、機率測度'),
    ('ch05', '外測度', '定義在所有集合上的上界、次可加、測度⇒外測度'),
    ('ch06', 'Carathéodory 可測集', '判準、充分條件、封閉性、不交時的可加性'),
    ('ch07', 'Carathéodory 定理', '關鍵估計、可數聯集可測、外測度升級成測度'),
    ('ch08', 'Lebesgue 外測度', '區間覆蓋、下確界、可逼近性、可數次可加'),
    ('ch09', '區間的長度', '有限覆蓋不等式、λ*([p,q]) = q − p'),
    ('ch10', 'Lebesgue 測度', '半直線可測、λ((p,q]) = q − p、λ(ℝ) = 1'),
    ('ch11', '可測函數', '可測性的定義、代數封閉性、上確界'),
    ('ch12', '結語：測度論的地圖', '從上界到精確的主線、依賴總表、本庫的取捨'),
]

SIBLINGS = [
    ('calculus', '微積分：從直覺到形式化', '../calculus/index.html'),
    ('logic', '邏輯：從命題到形式化', '../logic/index.html'),
    ('algebra', '代數學：從運算律到群論', '../algebra/index.html'),
    ('geometry', '幾何學：從座標到定理', '../geometry/index.html'),
    ('probstat', '機率統計：從公理到中央極限定理', '../probstat/index.html'),
    ('linalg', '線性代數：從矩陣到特徵值', '../linalg/index.html'),
]

BOOK = Book(
    key='measure',
    title=TITLE,
    subtitle=SUBTITLE,
    chapters=CHAPTERS,
    snippets=SNIPPETS,
    src_dir=os.path.join(HERE, 'src'),
    out_dir=HERE,
    asset_prefix='../',
    siblings=SIBLINGS,
    desc='測度論：外測度、Carathéodory 定理與 Lebesgue 測度',
)

if __name__ == '__main__':
    run(BOOK)
