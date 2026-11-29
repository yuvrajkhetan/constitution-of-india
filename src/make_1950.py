"""The Constitution as adopted (26 November 1949), article by article, from the Lok Sabha Secretariat compilation
Constitution Amendment in India (2008), Annexure E (source/acts/compilation_LS2008.pdf, PDF pages 897 to 1140).

The pages print side headings in a margin (usually the outer one). Words are kept by their position on the page, so side headings, running heads and page numbers drop out. Writes data/text1950.json:
{article: [paragraph, ...]} plus the PDF page each article starts on.

Check: articles that no official note touches must come out word for word as today's official text (see check_1950)."""
import json, re, subprocess, collections

# a clause number starts a paragraph only after a sentence break, never inside a sentence ("under clause (2) which")
SPLIT = r"""(?<=[.;:—-])\s+(?=\((?:\d+[A-Z]?|[a-z]{1,4})\)\s)|(?<=[;,] and)\s+(?=\((?:\d+[A-Z]?|[a-z]{1,4})\)\s)|(?<=[;,] or)\s+(?=\((?:\d+[A-Z]?|[a-z]{1,4})\)\s)|\s(?=Provided (?:that|further|also))|\s(?=Explanation)"""

PDF = 'source/acts/compilation_LS2008.pdf'
FIRST, LAST = 897, 1140
WORD = re.compile(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>')


def page_lines(p):
    html = subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), '-bbox', PDF, '-'], capture_output=True, text=True).stdout
    dec = lambda w: ''.join(chr(ord(c) + 29) for c in w) if '\x03' in w else w  # the oath forms use a font shifted by 29
    ws = [(float(a), float(b), float(c), dec(w.replace('&amp;', '&').replace('&quot;', '"').replace('&#39;', "'")))
          for a, b, c, d, w in WORD.findall(html)]
    ws = [w for w in ws if not (re.fullmatch(r'\d{3,4}', w[3]) and (w[1] < 90 or w[1] > 760))]  # page numbers
    body = [w for w in ws if 60 < w[1] < 800 and 170 < w[0] < 419]  # side headings sit in either margin
    rows = collections.defaultdict(list)
    for x, y, xm, w in body:
        key = next((k for k in rows if abs(k - y) < 3), y)
        rows[key].append((x, w))
    out = [(min(x for x, _ in r), ' '.join(w for _, w in sorted(r))) for y, r in sorted(rows.items())]
    return [(x, t) for x, t in out if not re.fullmatch(r'\d{3,4}', t)]  # a page number on a line of its own


# The compilation's own misprints, each checked against the Gazette of India of 26 November 1949
# (source/original_1949, PDF page given): (article, as the compilation prints it, as the Gazette prints it, page)
PRINT_FIX = [
    ('216', 'from time-to-time,', 'from time to time,', 38),
    ('231', 'repsect', 'respect', 107),
    ('232', 'subordiante', 'subordinate', 107),
    ('238', 'immediatley', 'immediately', 55),
    ('278', 'contirbution', 'contribution', 134),
    ('306', 'ageement', 'agreement', 147),
    ('314', 'immmediately', 'immediately', 151),
    ('366', 'correspon-ding', 'corresponding', 183),
    ('388', 'Schedueld', 'Scheduled', 201),
    ('272', 'but if, Parliament by law so provides there', 'but, if Parliament by law so provides, there', 130),
]
# A line the 2008 print runs into the paragraph above, printed in the Gazette as its own line at clause level
# (article, the words it starts with, Gazette PDF page)
PARA_SPLIT = [('240', 'or both with such constitution', 114)]


# The Preamble, which the extract below skips (its capitals read as headings): from the Gazette of India of
# 26 November 1949, page 2347 (PDF page 1 of source/original_1949), checked against the page image
PREAMBLE_1949 = ['WE, THE PEOPLE OF INDIA, having solemnly resolved to constitute India into a SOVEREIGN DEMOCRATIC REPUBLIC and to secure to all its citizens:',
                 'JUSTICE, social, economic and political;', 'LIBERTY of thought, expression, belief, faith and worship;',
                 'EQUALITY of status and of opportunity;', 'and to promote among them all',
                 'FRATERNITY assuring the dignity of the individual and the unity of the Nation;',
                 'IN OUR CONSTITUENT ASSEMBLY this twenty-sixth day of November, 1949, do HEREBY ADOPT, ENACT AND GIVE TO OURSELVES THIS CONSTITUTION.']


def build(vocab):
    lines = []
    for p in range(FIRST, LAST + 1):
        for x, t in page_lines(p):
            lines.append((p, x, t))
    left = collections.Counter(round(x) for _, x, _ in lines).most_common(1)[0][0]
    def heading(i):
        for j in range(i, min(i + 3, len(lines))):
            p_, x_, t_ = lines[j]
            if not (x_ > left + 20 and len(t_) < 70 and not re.search(r'[.;:—]$', t_) and not re.match(r'^\(', t_)): return False
            if j + 1 < len(lines) and re.match(r'^\d{1,3}\. ', lines[j + 1][2]): return True
        return False
    arts, cur, start, expect = collections.OrderedDict(), None, {}, 1
    pre = []
    for i, (p, x, t) in enumerate(lines):
        if re.match(r'^(FIRST|SECOND|THIRD|FOURTH) SCHEDULE', t): break
        m = re.match(r'^(\d{1,3})\.\s+(.*)$', t)
        if m and int(m.group(1)) in (expect, expect + 1) and x < left + 30:
            cur = m.group(1); expect = int(cur) + 1; arts[cur] = []; start[cur] = p
            t = m.group(2)
            if not t: continue
        elif re.match(r'^PART [IVXL]+$', t) or (t.isupper() and len(t) > 3) or re.match(r'^CHAPTER [IVX]+', t, re.I):
            continue
        elif heading(i):
            continue  # a centred sub-heading such as "Right to Equality", up to three lines
        (arts[cur] if cur else pre).append(t)
    out = {}
    for n, ls in arts.items():
        text = ''
        for t in ls:
            if text.endswith('-'):
                a = re.search(r'(\S+)-$', text).group(1); b = t.split(' ')[0]
                text = text[:-1] + ('' if (a + b).lower().strip('.,;:') in vocab else '-') + t
            else:
                text = (text + ' ' + t) if text else t
        # paragraphs: a new one starts at each clause label, proviso and Explanation
        paras = re.split(SPLIT, text)
        out[n] = [re.sub(r'\) \((?=[ivx]+\))', ')(', re.sub(r' (?=[’,;:])| —', lambda m: m.group(0).strip(), s)).strip() for s in paras if s.strip()]
    for art, bad, good, _ in PRINT_FIX:
        hits = [i for i, p in enumerate(out[art]) if bad in p]
        assert len(hits) == 1, ('PRINT_FIX', art, bad)   # one paragraph (238 has the misprint twice in it)
        out[art][hits[0]] = out[art][hits[0]].replace(bad, good)
    for art, at, _ in PARA_SPLIT:
        hits = [i for i, p in enumerate(out[art]) if at in p and not p.startswith(at)]
        assert len(hits) == 1, ('PARA_SPLIT', art, at)
        a, b = out[art][hits[0]].split(at, 1)
        out[art][hits[0]:hits[0] + 1] = [a.rstrip(), at + b]
    return out, start


if __name__ == '__main__':
    text = json.load(open('site/text.json'))['a']
    vocab = set()
    for x in text.values():
        for _, s in x.get('p', []):
            vocab |= {w.lower().strip('.,;:()“”"') for w in re.sub(r'\{\d+\}|\[|\]|\*', ' ', s).split()}
    arts, start = build(vocab)
    arts['Preamble'] = PREAMBLE_1949
    json.dump({'_about': __doc__.strip().split('\n')[0], 'pages': start, 'a': arts}, open('data/text1950.json', 'w'), ensure_ascii=False, indent=0)
    print(len(arts), 'articles; first', list(arts)[:3], 'last', list(arts)[-3:])
