#!/usr/bin/env python3
"""從已組裝的 <Page>.html 反推 parts/<page>_body.html。

用途：parts/ 目錄遺失時，從成品頁面還原「散文 + {{code}} 佔位符」，
     讓 assemble.py 能重新產生頁面（程式碼區塊由 build_*.py 重新注入）。

用法：python3 restore_parts.py
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from assemble import HEAD, FOOT


def load_blocks(path):
    """讀取 build_*.py 產生的 code block 對照表（key -> html）。"""
    blocks = {}
    if not os.path.exists(path):
        return blocks
    cur = None
    buf = []
    for line in open(path, encoding='utf-8').read().split('\n'):
        if line.startswith('@@@'):
            if cur is not None:
                blocks[cur] = '\n'.join(buf).rstrip('\n')
            cur = line[3:]
            buf = []
        elif cur is not None:
            buf.append(line)
    if cur is not None:
        blocks[cur] = '\n'.join(buf).rstrip('\n')
    return blocks


def block_keys(script):
    """從 build_*.py 依序取出程式碼區塊的 key。"""
    src = open(os.path.join(HERE, script), encoding='utf-8').read()
    return re.findall(r"^(?:m?blk)\('(\w+)'", src, re.M)


def restore(page, script, out):
    html = open(os.path.join(HERE, page + '.html'), encoding='utf-8').read()
    prefix = HEAD[:HEAD.index('<title>')]
    j = html.find(prefix)
    if j < 0:
        raise SystemExit('HEAD 前綴找不到：%s' % page)
    head_end = html.index('<div class="quote">', j)
    sec_start = html.index('<section class="sec"', head_end)
    foot_start = html.index(FOOT.strip().split('\n')[0])
    body = html[sec_start:foot_start]

    keys = block_keys(script)
    blocks = re.findall(r'<pre class="lean"><code>.*?</code></pre>', body, re.S)
    if len(blocks) != len(keys):
        raise SystemExit('%s: 頁面有 %d 個區塊，build 腳本有 %d 個，不符'
                         % (page, len(blocks), len(keys)))
    for key, blk in zip(keys, blocks):
        body = body.replace(blk, '<pre class="lean"><code>{{%s}}</code></pre>' % key, 1)
    path = os.path.join(HERE, 'parts', out)
    open(path, 'w', encoding='utf-8').write(body)
    n = len(re.findall(r'\{\{(\w+)\}\}', body))
    print('restored %s: %d bytes, %d placeholders' % (out, len(body), n))
    return body


if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'parts'), exist_ok=True)
    restore('Calculus', 'build_calculus.py', 'calc_body.html')
    restore('ProbStat', 'build_probstat.py', 'prob_body.html')
