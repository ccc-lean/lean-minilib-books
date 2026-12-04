#!/usr/bin/env python3
"""從 Minilib 原始碼「逐字」抽出 Lean 片段並做語法上色。

設計原則：**程式碼不手抄**。
每個片段用 (模組, 起點 regex, 終點 regex) 定位，起點必須唯一命中，
終點取從起點往後第一個命中的行。原始碼插入或刪除行時不必重算行號。

用法：
    python3 leanhl.py                 # 自測：列出所有片段
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))     # tools/
ROOT = os.path.dirname(HERE)            # repo 根目錄
BOOKS = os.path.join(ROOT, 'html')      # html/：各本書的所在目錄

LEAN_DIR = os.environ.get(
    'MINILIB_LEAN_DIR',
    '/Users/Shared/ccc/project/lean-minilib-1.165/Minilib')

# ---------------------------------------------------------------- 語法上色
KEYWORDS = set("""
theorem def instance class abbrev structure axiom example by exact refine
rw simp intro intros have cases match with induction from at in let do
where section namespace end variable variables universe universes import
open scoped attribute noncomputable protected private opaque partial unsafe
apply constructor calc show decide rfl omega field_simp simp_all subst
try this fun λ forall_ Prop_ if then else return
""".split())

CORE_TYPES = set("""
Prop Type Sort Nat Int Bool True False String List Option Array Prod Sum
Fin Elem Lean.Mem
""".split())

IDENT = re.compile(r"[A-Za-z_][A-Za-z0-9_']*")
NUM = re.compile(r"\b\d+\b")


def collect_defined_names(path):
    """收集檔案中定義的名稱（theorem/def/class/abbrev/instance/結構欄位）。"""
    text = open(path, encoding='utf-8').read()
    names = set()
    for m in re.finditer(
            r"^\s*(?:@\[[^\]]*\]\s*)?(?:noncomputable\s+|partial\s+|private\s+|protected\s+)*"
            r"(theorem|def|abbrev|class|structure|instance)\s+([A-Za-z_][A-Za-z0-9_']*)",
            text, re.M):
        names.add(m.group(2))
    for m in re.finditer(r"^\s{2}([a-zA-Z_][A-Za-z0-9_']*)\s*:", text, re.M):
        names.add(m.group(1))
    for m in re.finditer(r"^\s+(?:@\[[^\]]*\]\s*)?theorem\s+([A-Za-z_][A-Za-z0-9_']*)",
                         text, re.M):
        names.add(m.group(1))
    return names


def _tokenize_line(line, defined):
    out = []
    i, n = 0, len(line)
    while i < n:
        ch = line[i]
        if ch == '-' and line.startswith('--', i):
            out.append((line[i:], 'cm'))
            break
        if ch == '"':
            j = i + 1
            while j < n:
                if line[j] == '\\':
                    j += 2
                    continue
                if line[j] == '"':
                    j += 1
                    break
                j += 1
            out.append((line[i:j], 'str'))
            i = j
            continue
        if ch == '/' and line.startswith('/-', i):
            depth, j = 0, i
            while j < n:
                if line.startswith('/-', j):
                    depth += 1
                    j += 2
                elif line.startswith('-/', j):
                    depth -= 1
                    j += 2
                    if depth == 0:
                        break
                else:
                    j += 1
            else:
                j = n
            out.append((line[i:j], 'cm'))
            i = j
            continue
        m = IDENT.match(line, i)
        if m:
            word = m.group(0)
            if word in KEYWORDS:
                out.append((word, 'kw'))
            elif word in defined:
                out.append((word, 'bi'))
            elif word[:1].isupper() and word not in CORE_TYPES:
                out.append((word, 'bi'))
            else:
                out.append((word, ''))
            i = m.end()
            continue
        m = NUM.match(line, i)
        if m:
            out.append((m.group(0), 'num'))
            i = m.end()
            continue
        out.append((ch, ''))
        i += 1
    return out


def _esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def _colorize(text, defined):
    out = []
    for raw, kind in _tokenize_line(text, defined):
        esc = _esc(raw)
        out.append('<span class="%s">%s</span>' % (kind, esc) if kind else esc)
    return ''.join(out)


def highlight(text, defined):
    return '\n'.join(_colorize(line, defined) for line in text.split('\n'))


# ---------------------------------------------------------------- 片段抽取
_CACHE = {}


def lines_of(module):
    if module not in _CACHE:
        path = os.path.join(LEAN_DIR, module + '.lean')
        if not os.path.exists(path):
            raise SystemExit('找不到 Lean 檔案：%s' % path)
        _CACHE[module] = open(path, encoding='utf-8').read().split('\n')
    return _CACHE[module]


def _find(module, pattern, start_from=1):
    ls = lines_of(module)
    rx = re.compile(pattern)
    hits = [i for i, l in enumerate(ls, 1) if i >= start_from and rx.search(l)]
    return hits


def snippet(module, start_re, end_re, end_occ=1, trim=True, start_occ=None):
    """取出 [起點行, 終點行]（1-based，含兩端），回傳原始文字。

    終點錨點可寫成：
      * ``'@next'``：直到下一個頂層宣告之前（**含**下一個宣告的文件註解）；
      * ``'@decl'``：直到下一個頂層宣告（或章節邊界）的文件註解之前（不含）。

    ``start_occ`` 給定時取第 n 個符合起點 regex 的行；未給定時要求起點<strong>唯一</strong>。
    """
    hits = _find(module, start_re)
    if start_occ is None:
        if len(hits) != 1:
            raise SystemExit('起點錨點不唯一（%s / %r）：%s' % (module, start_re, hits))
        a = hits[0]
    else:
        if len(hits) < start_occ:
            raise SystemExit('起點錨點找不到（%s / %r）' % (module, start_re))
        a = hits[start_occ - 1]
    if end_re == '@next':
        b = _next_decl(module, a)
    elif end_re == '@decl':
        b = _next_decl_start(module, a) - 1
    else:
        ends = _find(module, end_re, start_from=a)
        if len(ends) < end_occ:
            raise SystemExit('終點錨點找不到（%s / %r）' % (module, end_re))
        b = ends[end_occ - 1]
    if b < a:
        raise SystemExit('終點早於起點（%s）' % module)
    ls = lines_of(module)
    block = ls[a - 1:b]
    return '\n'.join(_trim(block) if trim else block)


DECL_START = re.compile(r'^(theorem|lemma|def|abbrev|instance|structure|class|'
                         r'axiom|noncomputable|protected|private|opaque|partial)\b')
BOUNDARY = re.compile(r'^(end|namespace|section|open|variable|set_option|omit|include)\b|^/-!')
DOC_START = re.compile(r'^\s*/-')


def _next_decl_start(module, start_line):
    """下一個頂層宣告（連同其文件註解）的起始行（1-based）。

    「章節邊界」（``end``／``namespace``／``open``／``variable``／``/-!`` 標題）
    也算邊界，避免把這些樣板行算進前一個宣告的區塊。

    找不到時回傳 ``len(lines) + 1``。
    """
    ls = lines_of(module)
    for i in range(start_line, len(ls)):
        if not (DECL_START.match(ls[i]) or BOUNDARY.match(ls[i])):
            continue
        j = i
        while j >= 0 and ls[j].strip() != '' and not DOC_START.match(ls[j]):
            j -= 1
        return j + 1
    return len(ls) + 1


def _next_decl(module, start_line):
    """回傳下一個頂層宣告的<strong>區塊起始行</strong>（往前吃掉文件註解）。"""
    ls = lines_of(module)
    for i in range(start_line, len(ls)):
        if not DECL.match(ls[i]):
            continue
        j = i
        while j >= 0 and ls[j].strip() != '' and '/-' not in ls[j]:
            j -= 1
        return max(j, 0)
    return len(ls)


DECL = re.compile(r'^(theorem|lemma|def|abbrev|instance|structure|class|axiom|'
                  r'noncomputable|protected|private|opaque|partial|end|/-!)')
DOC = re.compile(r'^\s*/-')


def _trim(block):
    """去掉尾端「下一個宣告的標頭」——終點錨點常落在下一個定理的第一行。"""
    out = list(block)
    changed = True
    while changed and len(out) >= 2:
        changed = False
        while out and out[-1].strip() == '':
            out.pop()
        if len(out) < 2 or not DECL.match(out[-1]):
            break
        # 找出這個宣告區塊（含文件註解）的起點
        j = len(out) - 2
        while j >= 0 and out[j].strip() != '' and '/-' not in out[j]:
            j -= 1
        if j < 0:
            break
        if out[j].strip() == '':
            del out[j + 1:]
        else:
            if j == 0:
                break        # 會把整塊刪掉，不做
            del out[j:]
        changed = True
    while out and out[-1].strip() == '':
        out.pop()
    return out


def snippet_html(module, start_re, end_re, end_occ=1):
    raw = snippet(module, start_re, end_re, end_occ)
    defined = collect_defined_names(os.path.join(LEAN_DIR, module + '.lean'))
    return highlight(raw, defined)


if __name__ == '__main__':
    # 自我測試：印出指定書的所有 Lean 片段
    # 用法：python3 leanhl.py [書名]（預設 calculus）
    import importlib.util
    names = sys.argv[1:] or ['calculus']
    SNIPPETS = {}
    for nm in names:
        path = os.path.join(BOOKS, nm, 'snippets.py')
        spec = importlib.util.spec_from_file_location('snippets_%s' % nm, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        # 不同書可能用到相同的 key（例如 `st_file_head`），加上書名前綴避免互相覆蓋
        for k, v in mod.S.items():
            SNIPPETS['%s/%s' % (nm, k) if len(names) > 1 else k] = v
    for key, spec in SNIPPETS.items():
        mod, s, e = spec[0], spec[1], spec[2]
        # spec[3] 可能是 opts dict（{'trim': bool, 'label': str}），也可能是 end_occ
        occ, trim, socc = 1, True, None
        if len(spec) > 3:
            if isinstance(spec[3], int):
                occ = spec[3]
            elif isinstance(spec[3], dict):
                trim = spec[3].get('trim', True)
                socc = spec[3].get('start_occ')
        txt = snippet(mod, s, e, occ, trim, socc)
        print('--- %s (%s, %d 行)' % (key, mod, len(txt.split('\n'))))
        print(txt)
        print()
