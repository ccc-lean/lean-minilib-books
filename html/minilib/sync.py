#!/usr/bin/env python3
"""一鍵同步：重建所有頁面並驗證與 Minilib/*.lean 的逐行一致性。

用法：python3 sync.py

步驟：
  1. build_calculus.py / build_probstat.py 產生程式碼區塊與變數 metadata
  2. assemble.py 合成頁面
  3. verify_code.py 逐行比對頁面中的程式碼與原始碼
  4. 檢查每個 ⟦id⟧ 標記都能對應到一筆變數說明（無孤兒標記、無未使用變數）
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = ['Logic', 'Algebra', 'Set', 'Geometry', 'Calculus', 'ProbStat']


def run(*args):
    r = subprocess.run([sys.executable] + list(args), cwd=HERE,
                       capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout)
        print(r.stderr)
        raise SystemExit('指令失敗：%s' % ' '.join(args))
    return r.stdout


def main():
    print('== 產生區塊 ==')
    print(run('build_calculus.py').strip())
    print(run('build_probstat.py').strip())

    print('== 組裝頁面 ==')
    print(run('assemble.py', 'calculus').strip())
    print(run('assemble.py', 'probstat').strip())

    print('== 逐行驗證 ==')
    ok = True
    for page in PAGES:
        out = run('verify_code.py', page)
        bad = [l for l in out.split('\n') if '不符' in l and not l.rstrip().endswith('0')]
        status = 'OK ' if not bad else 'FAIL'
        print('[%s] %-10s %s' % (status, page, out.strip().split('\n')[-1]))
        if bad:
            ok = False
            for b in bad:
                print('    ', b)

    print('== 標記 / metadata 對應 ==')
    for page in PAGES:
        html = open(os.path.join(HERE, page + '.html'), encoding='utf-8').read()
        js = open(os.path.join(HERE, page.lower() + '-vars.js'), encoding='utf-8').read()
        ids = set(re.findall(r'⟦([^⟧]+)⟧', html))
        defined = set(re.findall(r'"([^"]+)":\s*\{n:', js))
        missing = sorted(ids - defined)
        unused = sorted(defined - ids)
        if missing or unused:
            ok = False
            print('[FAIL] %-10s missing=%s unused=%s' % (page, missing, unused))
        else:
            print('[OK ] %-10s %d 個標記全部對應' % (page, len(ids)))

    print('== 結果 ==')
    print('全部通過' if ok else '有問題需要修正')
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
