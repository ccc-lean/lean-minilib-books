#!/usr/bin/env python3
"""產生互動式 HTML 章節：從 Minilib/*.lean 抽出程式碼區塊並做語法上色。

用法見 build_pages.py。設計重點：
  * 程式碼「逐字」來自原始碼，不手抄 → 不可能與原檔不一致
  * ⟦id⟧ 標記由 (行號, 識別字, 第幾次出現) 定位 → 位置精確
"""
import re

LEAN_DIR = '/Users/Shared/ccc/project/lean-minilib/Minilib'

KEYWORDS = set("""
theorem def instance class abbrev structure axiom example by exact refine
rw simp intro intros have cases match with induction from at in let do
where section namespace end variable variables universe universes import
open scoped attribute noncomputable protected private opaque partial unsafe
apply constructor calc show decide rfl omega field_simp simp_all subst
try this fun λ forall_ Prop_ if then else return
""".split())

# 核心型別：不著色（與 Logic.html 的既有風格一致）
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
    # class / structure 的欄位（在 where 之後的欄位名）
    for m in re.finditer(r"^\s{2}([a-zA-Z_][A-Za-z0-9_']*)\s*:", text, re.M):
        names.add(m.group(1))
    # namespace 內的 theorem 名（縮排 2 空格開頭）
    for m in re.finditer(r"^\s+(?:@\[[^\]]*\]\s*)?theorem\s+([A-Za-z_][A-Za-z0-9_']*)",
                         text, re.M):
        names.add(m.group(1))
    return names


def _tokenize_line(line, defined):
    """把一行 Lean 切成 (文字, 類別) 的序列。"""
    out = []
    i = 0
    n = len(line)
    while i < n:
        ch = line[i]
        # 行註解
        if ch == '-' and line.startswith('--', i):
            out.append((line[i:], 'cm'))
            break
        # 字串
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
        # 區塊註解開頭 /- （單行內處理）
        if ch == '/' and line.startswith('/-', i):
            # 找對應的 -/（支援巢狀）
            depth = 0
            j = i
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


MARKER = re.compile(r'⟦[^⟧]*⟧')


def highlight(text, defined):
    """把純文字（含 ⟦id⟧ 標記）轉成帶 span 的 HTML。"""
    lines = []
    for line in text.split('\n'):
        pieces = []
        # 先把 ⟦id⟧ 標記切出來（原子），其餘部分做語法上色
        pos = 0
        for m in MARKER.finditer(line):
            pieces.append(_colorize(line[pos:m.start()], defined))
            pieces.append(m.group(0))
            pos = m.end()
        pieces.append(_colorize(line[pos:], defined))
        lines.append(''.join(pieces))
    return '\n'.join(lines)


def _colorize(text, defined):
    """把一段（不含標記的）文字上色成 HTML。"""
    out = []
    for raw, kind in _tokenize_line(text, defined):
        esc = _esc(raw)
        if kind:
            out.append('<span class="%s">%s</span>' % (kind, esc))
        else:
            out.append(esc)
    return ''.join(out)


def render_block(path, start, end, markers, defined=None):
    """取出 [start, end] 行（1-based，含兩端），套上標記與上色。

    path 可以是單一模組路徑，也可以是 [(路徑, 起, 止), ...] 的片段串列：
    微積分層已拆成 Order／Real／Limits／RealAnalysis 四個檔案，
    同一個「概念段落」可能橫跨多個檔案，故允許多片段拼接。
    """
    if isinstance(path, (list, tuple)):
        parts = []
        for seg in path:
            if len(seg) == 3:
                p, a, b = seg
            else:
                p, a, b = seg[0], seg[1], seg[2]
            parts.append((p, a, b))
        if defined is None:
            defined = set()
            for p, _, _ in parts:
                defined |= collect_defined_names(p)
        chunks = []
        for p, a, b in parts:
            src = open(p, encoding='utf-8').read().split('\n')
            chunks.append((p, a, b, src[a - 1:b]))
        raw_lines = []
        line_map = []          # (絕對行號, 片段索引)
        for si, (p, a, b, lines) in enumerate(chunks):
            for off, ln in enumerate(lines):
                raw_lines.append(ln)
                line_map.append((a + off, si))
        marks = {}
        for line_no, ident, occ, mid in markers:
            marks.setdefault(line_no, []).append((ident, occ, mid))
        out = []
        for ln, (line_no, _si) in zip(raw_lines, line_map):
            for ident, occ, mid in marks.get(line_no, []):
                ln = _wrap_nth(ln, ident, occ, mid)
            out.append(ln)
        return highlight('\n'.join(out), defined)

    if defined is None:
        defined = collect_defined_names(path)
    src = open(path, encoding='utf-8').read().split('\n')
    block = src[start - 1:end]
    # 標記： (行號(絕對), 識別字, 第幾次出現, id)
    marks = {}
    for line_no, ident, occ, mid in markers:
        marks.setdefault(line_no, []).append((ident, occ, mid))

    out = []
    for offset, line in enumerate(block):
        line_no = start + offset
        for ident, occ, mid in marks.get(line_no, []):
            line = _wrap_nth(line, ident, occ, mid)
        out.append(line)
    return highlight('\n'.join(out), defined)


IDENT_CHAR = r"[A-Za-z0-9_']"


def _wrap_nth(line, ident, occ, mid):
    """把一行中第 occ 次出現的 ident（整詞）整個換成 ⟦mid⟧。

    與 Logic.html 的既有慣例一致：標記取代變數名本身，
    顯示名稱由 vars.js 的 n 欄位提供。

    邊界處理：Lean 識別字可含撇號（如 `f'`），故邊界不能
    用 \\b（撇號非文字元），改用自訂的前後界規則。
    """
    pattern = r'(?<![A-Za-z0-9_\'])' + re.escape(ident) + r'(?![A-Za-z0-9_\'])'
    count = 0
    pos = 0
    while True:
        m = re.search(pattern, line[pos:])
        if not m:
            return line
        count += 1
        s = pos + m.start()
        e = pos + m.end()
        if count == occ:
            return line[:s] + '⟦' + mid + '⟧' + line[e:]
        pos = e
