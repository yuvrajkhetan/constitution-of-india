"""The wording an Amendment Act put into an article, read from the Act itself.

For Acts 1 to 94 the text is the Lok Sabha compilation's digital text (source/acts/compilation_LS2008.pdf, side
headings removed by position, see make_1950.page_lines); for later Acts, the Gazette copy's own text layer
(source/acts/text/NNN.txt). blocks(act, art) returns the quoted passages in the sections that amend article art, each
as {'label': '(2)' or '71.' or '', 'text': ..., 'intro': the amending words before it}."""
import re, json, os, functools

LS_PAGES = {int(k): v for k, v in json.load(open(os.path.join(os.path.dirname(__file__), 'data/ls_act_pages.json'))).items()}


# The Lok Sabha compilation's misprints in the Acts' wording, each checked against the Act's own copy
# (act: [(as the compilation prints it, as the Act reads, where checked)])
ACT_FIX = {
    1: [('provisions of the part,', 'provisions of this Part,', 'acts/001.pdf, page 2 (printed page 532)'),
        # the check of every Act passage the earlier versions use against the Acts' page images, 29 November 2026
        ('(2) In this article—', '(2) In this article,—', 'acts/001.pdf, page 2'),
        ('in that area and shall also include', 'in that area, and shall also include', 'acts/001.pdf, page 2'),
        ('in relation to an estate shall include', 'in relation to an estate, shall include', 'acts/001.pdf, page 2'),
        ('Regulations—Without', 'Regulations.—Without', 'acts/001.pdf, page 2'),
        ('become void on the ground that such Act', 'become void, on the ground that such Act', 'acts/001.pdf, page 2'),
        ('provisions of this part', 'provisions of this Part', 'acts/001.pdf, page 2'),
        ('any judgement, decree', 'any judgment, decree', 'acts/001.pdf, page 2'),
        ('making any law, relating to—', 'making any law relating to,—', 'acts/001.pdf, page 1'),
        ('Rajpramukh thereof;” shall be substituted. 12.', 'Rajpramukh thereof,” shall be substituted. 12.', 'acts/001.pdf, page 3')],
    15: [('request any person, who has held', 'request any person who has held', 'acts/015.pdf, page 2'),
         ('so to do”.', 'so to do.”.', 'acts/015.pdf, page 2'),
         ('to any Government authority or person', 'to any Government, authority or person', 'acts/015.pdf, page 2'),
         ('(e) If, in respect', '(3) If, in respect', 'acts/015.pdf, page 3'),
         ('as aforesaid a question arises', 'as aforesaid, a question arises', 'acts/015.pdf, page 3')],
    22: [('(Whether wholly or in part)', '(whether wholly or in part)', 'acts/022.pdf, page 1'),
         ('may, in particular—', 'may, in particular,—', 'acts/022.pdf, page 1'),
         ('amending this Constitution”.', 'amending this Constitution.”.', 'acts/022.pdf, page 2'),
         ('such committee”.', 'such committee.”.', 'acts/022.pdf, page 2')],
    27: [('article 239A , the administrator', 'article 239A, the administrator', 'acts/027.pdf, page 2'),
         ('any such law is referred to', 'any such law as is referred to', 'acts/027.pdf, page 2'),
         ('article 239A but every such', 'article 239A, but every such', 'acts/027.pdf, page 2'),
         ('so far as on Ordinance', 'so far as an Ordinance', 'acts/027.pdf, page 2'),
         ('makes any provisions which', 'makes any provision which', 'acts/027.pdf, page 2'),
         ('any such law as it referred to', 'any such law as is referred to', 'acts/027.pdf, page 2'),
         ('Explanation—In this article', 'Explanation.—In this article', 'acts/027.pdf, page 3')],
    28: [('Secretary of State in council to a civil service', 'Secretary of State in Council to a civil service', 'acts/028.pdf, page 2'),
         ('power of any Legislature or other', 'power of any legislature or other', 'acts/028.pdf, page 2'),
         ('the ‘Dominion of India or a Province thereof’', 'the Dominion of India or a Province thereof', 'acts/028.pdf, page 2')],
    42: [('members and committees at the commencement', 'members and committees, at the commencement', 'acts/042.pdf'),
         ('provision of this Constitution the Supreme Court', 'provision of this Constitution, the Supreme Court', 'acts/042.pdf'),
         ('the Supreme Court is satisfied —', 'the Supreme Court is satisfied,—', 'acts/042.pdf'),
         ('Central law, or as the case may be,', 'Central law or, as the case may be,', 'acts/042.pdf'),
         ('a copy of its judgement on such', 'a copy of its judgment on such', 'acts/042.pdf'),
         ('conformity with such judgement by', 'conformity with such judgment by', 'acts/042.pdf'),
         ('or any of them— (a)', 'or any of them,— (a)', 'acts/042.pdf'),
         ('proceedings relating to a petition under clause (1) unless', 'proceedings relating to, a petition under clause (1) unless', 'acts/042.pdf'),
         ('acquisition of any property for such acquisition of any property for such execution, by the government', 'acquisition of any property for such execution, by the Government', 'acts/042.pdf'),
         ('(1) if, on an application', '(1) If, on an application', 'acts/042.pdf'),
         ('dispose of all cases itself', 'dispose of all the cases itself', 'acts/042.pdf'),
         ('to any other High Court”.', 'to any other High Court.”.', 'acts/042.pdf'),
         ('Judges of the Supreme Court, who shall sit', 'Judges of the Supreme Court who shall sit', 'acts/042.pdf'),
         ('for more convenient transaction', 'for the more convenient transaction', 'acts/042.pdf'),
         ('Explanation—In this clause, the expression ‘Population’ means', 'Explanation.—In this clause, the expression “population” means', 'acts/042.pdf'),
         ('reference in the explanation to', 'reference in this Explanation to', 'acts/042.pdf'),
         ('and for being a member of either', 'and for being, a member of either', 'acts/042.pdf'),
         ('on any such question the President', 'on any such question, the President', 'acts/042.pdf'),
         ('any judgement of any inferior court', 'any judgment of any inferior court', 'acts/042.pdf'),
         ('shall not have power to make laws', 'shall not have, power to make laws', 'acts/042.pdf'),
         ('any of the matter referred to', 'any of the matters referred to', 'acts/042.pdf'),
         ('(4) In this article—', '(4) In this article,—', 'acts/042.pdf'),
         ('(iii) which is intended or which', '(iii) which is intended, or which', 'acts/042.pdf'),
         ('(v) which is intended or which is part of a scheme which is intended to threaten', '(v) which is intended, or which is part of a scheme which is intended, to threaten', 'acts/042.pdf'),
         ('“anti-national association”; means', '“anti-national association” means', 'acts/042.pdf'),
         ('functioning of, for the speedy disposal of cases by, and enforcement of', 'functioning of, and for the speedy disposal of cases by, and the enforcement of', 'acts/042.pdf'),
         ('disputes, complaints or offences', 'disputes, complaints, or offences', 'acts/042.pdf'),
         ('in any other provisions of this Constitution', 'in any other provision of this Constitution', 'acts/042.pdf'),
         ('article 239B. (c)', 'article 239B; (c)', 'acts/042.pdf'),
         ('a matter in the State in a Central Act', 'a matter in the State List in a Central Act', 'acts/042.pdf'),
         ('compassion of living creatures', 'compassion for living creatures', 'acts/042.pdf'),
         ('shall until, the relevant figures, for the first', 'shall, until the relevant figures for the first', 'acts/042.pdf'),
         ('relevant figures of the first census', 'relevant figures for the first census', 'acts/042.pdf'),
         ('“103. (1) if any question arises', '“103. (1) If any question arises', 'acts/042.pdf'),
         ('“192. (1) if any question arises', '“192. (1) If any question arises', 'acts/042.pdf')],
    89: [('annually and such other times', 'annually and at such other times', 'acts/089.pdf, page 2')],
}


def fix_act(act, text):
    for bad, good, _ in ACT_FIX.get(act, []):
        pat = r'\s+'.join(map(re.escape, bad.split()))
        assert len(re.findall(pat, text)) == 1, ('ACT_FIX', act, bad)
        text = re.sub(pat, good, text)
    return text


@functools.lru_cache(None)
def act_text(act):
    if act in LS_PAGES:
        import make_1950
        end = LS_PAGES.get(act + 1, LS_PAGES[act] + 40)
        lines = [t for p in range(LS_PAGES[act], end + 1) for _, t in make_1950.page_lines(p)]
        # the compilation runs the next Act on from the same page: stop at the next Act's title
        out, titles = [], 0
        for t in lines:
            if re.fullmatch(r'[IVXLC]+', t.strip()): continue      # the next Act's number, printed above its title
            if re.match(r'^THE CONSTITUTION \(', t):
                titles += 1
                if titles == 2: break
            out.append(t)
        text = '\n'.join(out)
        # the compilation's running heads, which can land mid-line
        text = fix_act(act, text)
        return re.sub(r'\s*\b(?:CONSTITUTION AMENDMENT IN INDIA|AMENDMENT IN INDIA|CONSTITUTION AMENDMENT)\b\s*', ' ', text)
    f = f'source/acts/text/{act:03d}.txt'
    if not os.path.exists(f): return None
    out = []
    for line in open(f).read().split('\n'):
        if len(line) - len(line.lstrip()) >= 80: continue   # the last word of a side heading, alone in the right margin
        segs = [x for x in re.split(r'\s{6,}', line.strip()) if x]
        out.append(max(segs, key=len) if len(segs) > 1 else (segs[0] if segs else ''))   # side headings sit in a gap
    return '\n'.join(out)


def sections(text):
    """the Act's numbered sections: (number, text)"""
    parts = re.split(r'\n(?=\d{1,2}\.\s+(?:\(\d\)\s+)?[A-Z“"])', '\n' + text)
    out = []
    for p in parts:
        m = re.match(r'(\d{1,2})\.\s', p)
        if m: out.append((m.group(1), p))
    return out


@functools.lru_cache(None)
def bigrams():
    T = json.load(open(os.path.join(os.path.dirname(__file__), 'site/text.json')))['a']
    ws = ' '.join(re.sub(r'\{\d+\}|\[|\]|\*|[^\w\s-]', ' ', s).lower() for x in T.values() for _, s in x.get('p', [])).split()
    return {p + ' ' + q for p, q in zip(ws, ws[1:])}


@functools.lru_cache(None)
def vocab():
    T = json.load(open(os.path.join(os.path.dirname(__file__), 'site/text.json')))['a']
    return {w.lower().strip('.,;:()“”"') for x in T.values() for _, s in x.get('p', []) for w in re.sub(r'\{\d+\}|\[|\]|\*', ' ', s).split()}


def join(s):
    # a word split at a line end: rejoined if the whole is a real word ("not-/withstanding"), else the hyphen stays
    s = re.sub(r'(\w+)-[ \t]*\n\s*(\w+)', lambda m: (m.group(1) + m.group(2)) if (m.group(1) + m.group(2)).lower() in vocab() else (m.group(1) + '-' + m.group(2)), s)
    s = re.sub(r'(\w+)- (\w+)', lambda m: (m.group(1) + m.group(2)) if (m.group(1) + m.group(2)).lower() in vocab() else m.group(0), s)
    return re.sub(r'\s+', ' ', s).strip()


@functools.lru_cache(None)
def gazette_text(act):
    """the Gazette copy's text layer, for an Act we also read from the compilation (None if we hold no Gazette copy)"""
    if act not in LS_PAGES or not os.path.exists(f'source/acts/{act:03d}.pdf') or not os.path.exists(f'source/acts/text/{act:03d}.txt'): return None
    if act == 42: return None   # its Gazette copy is a scan with no text; text/042.txt is not the Gazette's
    out = []
    for line in open(f'source/acts/text/{act:03d}.txt').read().split('\n'):
        if len(line) - len(line.lstrip()) >= 80: continue
        segs = [x for x in re.split(r'\s{6,}', line.strip()) if x]
        x = max(segs, key=len) if len(segs) > 1 else (segs[0] if segs else '')
        if re.fullmatch(r'\d+[A-Z]*\.|Amend-|ment of|ments of|articles?|[\dA-Z, ]+and \d+[A-Z]*\.', x): x = ''   # a side heading's own line
        out.append(x)
    return '\n'.join(out).replace('"', '“')


def _fill_dropped(b, gaz):
    """the compilation now and then drops a word the Gazette copy prints ("the satisfaction of [the] administrator",
    38th Amendment, s. 4): put back up to three words the Gazette has between two words both copies share, when each
    is a word the Constitution uses (the Gazette scans have OCR slips, so nothing else is taken from them)"""
    import difflib
    g = [x for x in gaz if x['section'] == b['section'] and x['label'] == b['label'] and bool(x.get('words')) == bool(b.get('words'))]
    if len(g) != 1: return b
    a, z = b['text'].split(), g[0]['text'].split()
    key = lambda w: re.sub(r'[^\w]', '', w.lower())
    out = list(a)
    for op, i1, i2, j1, j2 in reversed(difflib.SequenceMatcher(None, [key(w) for w in a], [key(w) for w in z], autojunk=False).get_opcodes()):
        seq = [key(a[i1 - 1])] + [key(w) for w in z[j1:j2]] + [key(a[i1])] if 0 < i1 < len(a) else []
        if op == 'insert' and seq and j2 - j1 <= 3 and all(key(w) in vocab() and w == key(w) and w not in ('and', 'or') for w in z[j1:j2]) \
                and all(p + ' ' + q in bigrams() for p, q in zip(seq, seq[1:])):   # and every word pair it makes is one the Constitution uses
            out[i1:i1] = z[j1:j2]
    return dict(b, text=' '.join(out)) if out != a else b


def blocks(act, art):
    t = act_text(act)
    if not t: return []
    out = _blocks(act, art, t)
    gt = gazette_text(act)
    if gt and out: out = [_fill_dropped(b, _blocks(act, art, gt)) for b in out]
    if not out and not re.match(r'\d', art): return out   # the Preamble: only its own sections
    if not out:   # a new article: "after article 342 ... namely:— '342A. ...'"
        num = art.replace('-', '')
        base = re.match(r'\d+', num).group()
        out = [b for b in _blocks(act, base, t) if re.match(re.escape(num) + r'\.\s', b['text'])]
        if not out:   # the compilation misprints the new number ("226." for "226A.") after "after article 226 ... inserted"
            cand = [b for b in _blocks(act, base, t) if re.match(re.escape(base) + r'\.\s', b['text']) and re.search(r'[Aa]fter article ' + base + r'\b.*the following article shall be inserted', b['intro'])]
            if len(cand) == 1: out = [dict(cand[0], text=num + cand[0]['text'][len(base):])]
    return out


def _blocks(act, art, t):
    num = art.replace('-', '')
    pat = re.compile(r'(?:\bIn|\bFor|\bin|\bfor|\bAfter|\bafter|\bBefore|\bbefore|\bof) (?:the said )?articles? (?:[\dA-Z]+,? (?:and )?)*' + re.escape(num) + r'\b|Article ' + re.escape(num) + r'\.—')
    if art == 'Preamble': pat = re.compile(r'\b[Ii]n the Preamble\b')
    out = []
    for no, sec in sections(t):
        if not pat.search(join(sec)): continue
        s = join(sec)
        # quoted passages: from an opening quotation mark after "namely:—" / "substitute—" / "insert—" to its close
        for m in re.finditer(r'(?:namely\s*:?\s*[—-]+|substitute\s*[—-]+|insert\s*[—-]+|added\s*,?\s*namely\s*:?\s*[—-]+)\s*(?:new articles? [\dA-Z ]{1,8}\.\s*)?(\(\w+\)\s*)?[“"‘\']', s):
            rest = (m.group(1) or '') + s[m.end():]
            # the closing mark matches the opening one, so a quotation inside the passage does not end it
            close = '’\'' if s[m.end() - 1] in '‘\'' else '”"'
            after = r'(?=\s*\.\s*[”"’\']|\s*[;.,]|\s+and\b|\s*$|\s+[A-Z]{2,}|\s+\d{1,2}\.\s|\s+\([a-z]{1,3}\)\s|\s+\(\d{1,2}\)\s)'
            end = re.search('[' + close + ']' + after, rest) or re.search(r'[”"’\']' + after, rest)
            body = rest[:end.start()] if end else rest
            if end and body.count('“') > body.count('”') and rest[end.start()] == '”':
                # the compilation prints the same mark for both quotations, so the passage's own closing mark is lost
                # where it ends on a quotation: keep that quotation's close and the passage's full stop
                body = rest[:end.start() + 1] + ('.' if rest[end.start() + 1:end.start() + 2] == '.' else '')
            lab = re.match(r'(\(\w+\)|\d+[A-Z]*\.)', body)
            out.append({'section': no, 'label': lab.group(1) if lab else '', 'text': body.strip(), 'intro': s[max(0, m.start() - 160):m.start()]})
        # word-level instructions: 'for the words "X", the words "Y" shall be substituted' / 'the words "Y" shall be inserted'
        for m in re.finditer(r'the (?:words?|figures?|letters?|brackets?)(?:[,\s]+(?:and\s+)?(?:words?|figures?|letters?|brackets?))*[,\s]*[“"‘]([^”"’]{1,400})[”"’]\s*shall be (?:substituted|inserted|added)', s):
            out.append({'section': no, 'label': '', 'text': m.group(1).strip(), 'intro': 'words', 'words': True})
    return out


if __name__ == '__main__':
    import sys
    for a, n in [(39, '71'), (4, '31'), (11, '71'), (15, '226'), (6, '269'), (7, '240'), (10, '240'), (42, '170'), (44, '226'), (32, '371'), (89, '338')]:
        bs = blocks(a, n)
        print(f'== {a} {n}: {len(bs)} blocks')
        for b in bs[:4]: print('   s.', b['section'], b['label'], '|', b['text'][:110], '...', b['text'][-50:])
