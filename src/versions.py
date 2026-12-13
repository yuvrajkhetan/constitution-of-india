"""Every version of every article, rebuilt from today's official text by undoing each recorded change, newest first,
then checked against the text as adopted (data/text1950.json, from make_1950.py).

Changes come from the official notes (fh, with the multi-step notes of data/hist_chain.json) and from the Amendment
Acts (fa, data/hist_acts.json), all already checked by make_data.py. Today's text marks changes as {k}[...] and {k}***.

Undoing a change, newest first:
  added words, clause or article                  -> removed
  replaced or removed words quoted in a note or Act -> the quoted words come back
  replaced or removed words not quoted             -> a placeholder, filled from the 1950 text at the end
  a whole article replaced (note on its heading)   -> a placeholder for the whole article
  a change no word records (added in 1976 and removed in 1979, wording unknown) -> the versions in between are
                                                     marked as not available
Never-in-force changes, struck-down words (still printed) and notes that change no words are skipped.

The check: with every change undone, the text must line up with the 1950 text. Where they differ:
  - a placeholder lines up with one gap: the gap supplies its words;
  - words restored from a note's quotation differ slightly (the note says "or Rajpramukh", clause (4) said
    "or the Rajpramukh"): the 1950 wording is used, since it is what the article said;
  - words never amended differ slightly (the 2008 compilation's "practice" for the edition's "practise"): today's
    official wording is kept;
  - the 1950 text has words that one of the article's recorded omissions removed, at a place the edition does not
    mark: they are restored there in the versions before that omission;
  - anything else: the article is not rebuilt, and the reason is recorded.
Writes data/versions.json and prints the coverage. Run from src/."""
import json, re, difflib, collections, datetime, os, hashlib

# a clause number starts a paragraph only after a sentence break, never inside a sentence ("under clause (2) which")
SPLIT = r"""(?<=[.;:—-])\s+(?=\((?:\d+[A-Z]?|[a-z]{1,4})\)\s)|(?<=[;,] and)\s+(?=\((?:\d+[A-Z]?|[a-z]{1,4})\)\s)|(?<=[;,] or)\s+(?=\((?:\d+[A-Z]?|[a-z]{1,4})\)\s)|\s(?=Provided (?:that|further|also))|\s(?=Explanation)"""

T = json.load(open('site/text.json'))['a']
_PRE = json.load(open('site/core.json'))['pre']
T['Preamble'] = {'p': _PRE['p'], 'f': _PRE['f'], 'fh': _PRE['fh']}      # the Preamble's versions are built like an article's
# Articles changed after the official edition (make_data.py, data/post_edition.json): earlier wording is rebuilt from the
# edition's own text, notes and headings ('ed'), exactly as before; the text in force is then put in front (post_front).
POST = {}
for _n, _x in list(T.items()):
    if _x.get('ed'):
        POST[_n] = _x
        _m = len(_x['ed']['f'])
        T[_n] = dict(_x, p=_x['ed']['p'], f=_x['ed']['f'], h=_x['ed']['h'] or None, fh=(_x.get('fh') or [])[:_m])
E1950 = json.load(open('data/text1950.json'))['a']
AMD = {a['n']: a for a in json.load(open('site/core.json'))['amd']}
TITLES = {a_[0]: a_[1] for a_ in json.load(open('site/core.json'))['arts']}
START = '1950-01-26'


class Tok:
    __slots__ = ('k', 't', 'src', 'g')   # k: 'P' paragraph start (t = level), 'w' word, '?' unknown passage
    def __init__(s, k, t, src=None): s.k, s.t, s.src, s.g = k, t, src, False   # g: printed hard against the word before
    def __repr__(s): return f'{s.k}:{s.t}'


class Node:
    def __init__(s, k, kind, kids=None): s.k, s.kind, s.kids = k, kind, kids or []


TOK = re.compile(r'\{(\d+)\}\[|\{(\d+)\}\s*(?:\(([0-9A-Za-z]+)\)\s*)?(?:\*\s*){3,}|\{(\d+)\}|\]|[^\s\]{}]+')
LABEL = {}        # unknown piece -> the clause or entry letter it stood under ("(d)"), when the edition shows it


def parse(paras):
    root = Node(None, 'root'); st = [root]; lit = collections.Counter()   # the edition's own square brackets
    for lvl, s in paras:
        st[-1].kids.append(Tok('P', lvl))
        prev_end, prev_close = -1, False
        for m in TOK.finditer(re.sub(r'<[^>]+>', '', s)):
            t = m.group(0)
            hard = prev_close and m.start() == prev_end      # "Puducherry]]—": the dash follows the bracket with no space
            prev_end, prev_close = m.end(), t == ']'
            if m.group(1): n = Node(int(m.group(1)), 'br'); st[-1].kids.append(n); st.append(n)
            elif m.group(2):
                nd = Node(int(m.group(2)), 'om'); nd.label = m.group(3); st[-1].kids.append(nd)
            elif m.group(4): pass
            elif t == ']' and lit[len(st)]:
                lit[len(st)] -= 1
                last = next((x for x in reversed(st[-1].kids) if isinstance(x, Tok) and x.k == 'w'), None)
                if last: last.t += ']'
                else: st[-1].kids.append(Tok('w', ']'))
            elif t == ']' and len(st) > 1: st.pop()
            else:
                lit[len(st)] += t.count('[') - t.count(']')
                tk = Tok('w', t); tk.g = hard and re.match(r'[—:;,.)’”]', t) is not None
                st[-1].kids.append(tk)
    return root


def flat(node):
    out = []
    for x in node.kids: out += flat(x) if isinstance(x, Node) else [x]
    return out


def nodes(node, k):
    for i, x in enumerate(node.kids):
        if isinstance(x, Node):
            if x.k == k: yield node, i
            yield from nodes(x, k)


def flat_at(node, target):
    """the article's tokens, and the position where the node target sits among them"""
    out, at = [], [None]
    def go(nd):
        for y in nd.kids:
            if y is target: at[0] = len(out)
            if isinstance(y, Node): go(y)
            else: out.append(y)
    go(node)
    return out, (at[0] - 1 if at[0] else at[0])


def clause_before(seq, pos):
    """the number of the clause a position sits in (the nearest paragraph before it that starts with a number)"""
    if pos is None: return None
    for j in range(pos, -1, -1):
        if seq[j].k == 'P' and j + 1 < len(seq) and seq[j + 1].k == 'w':
            m = re.match(r'\((\d+[A-Z]?)\)', seq[j + 1].t)
            if m: return m.group(1)
    return None


def drop(node, pred):
    """remove matching tokens wherever they sit, keeping the note markers around them"""
    node.kids = [x for x in node.kids if not (isinstance(x, Tok) and pred(x))]
    for x in node.kids:
        if isinstance(x, Node): drop(x, pred)


def same_words(toks, tgt):
    """the tokens are these words; the last may end with other punctuation (the 12th Amendment wrote "(d) Goa, Daman
    and Diu." as the last entry; once entry (e) followed, it ended in a semicolon)"""
    got = [t.t if t.k == 'w' else None for t in toks]
    if got == tgt: return True
    return len(got) == len(tgt) and bool(tgt) and got[:-1] == tgt[:-1] and got[-1] is not None and got[-1].rstrip('.;:,') == tgt[-1].rstrip('.;:,') and got[-1].rstrip('.;:,') != got[-1]


def splice(node, first, count, rep):
    """replace count tokens starting at token first, in place, if they start and end in one node"""
    for x in [node] + [y for y in walk(node)]:
        ks = x.kids
        for i, y in enumerate(ks):
            if y is first:
                # the span may hold whole brackets ("Union territory of [Pondicherry]"): they go with the words they hold
                j, n_ = i, 0
                while j < len(ks) and n_ < count:
                    n_ += 1 if isinstance(ks[j], Tok) else len(flat(ks[j])); j += 1
                if n_ != count: return False
                x.kids = ks[:i] + rep + ks[j:]; return True
    return False


def walk(node):
    for x in node.kids:
        if isinstance(x, Node): yield x; yield from walk(x)


def depth_of(node, k, d=0):
    best = 0
    for x in node.kids:
        if isinstance(x, Node): best = max(best, d + 1 if x.k == k else 0, depth_of(x, k, d + 1))
    return best


ABBR = [(r'\bsub-cls?\.\s', lambda m: 'sub-clauses ' if 'cls' in m.group(0) else 'sub-clause '), (r'\barts\.\s', 'articles '),
        (r'\bart\.\s', 'article '), (r'\bcls\.\s', 'clauses '), (r'\bcl\.\s', 'clause '), (r'\bparas\.\s', 'paragraphs '),
        (r'\bpara\.\s', 'paragraph ')]
def expand(text):
    """official notes abbreviate when they quote ("art. 331"); the Constitution's own text never does"""
    for a, b in ABBR: text = re.sub(a, b, text)
    return text


def words(text, src):
    if isinstance(src, dict): text = expand(text)
    return [Tok('w', w, src) for w in text.split()]


VAR = {'practise': 'practice', 'coordination': 'co ordination', 'seniormost': 'senior most', 'inlcuding': 'including'}
def norm(w):
    w = w.lower().replace('’', "'")
    w = re.sub(r'[-—–]', ' ', w)
    w = re.sub(r'[^a-z0-9 ]', '', w)
    return [VAR.get(x, x) for x in ' '.join(VAR.get(y, y) for y in w.split()).split()]


def seq_norm(toks):
    """normalised words, each with the token it came from; placeholders kept as their token"""
    out = []
    for t in toks:
        if t.k == 'w': out += [(x, t) for x in norm(t.t)]
        elif t.k == '?': out.append((None, t))
    return out


def e_tokens(n, base=None):
    """the 1950 article (or another base text) as tokens, with paragraph starts"""
    out, letter = [], ''
    for p in (base if base is not None else E1950[n]):
        if isinstance(p, (tuple, list)): out.append(Tok('P', p[0])); out += words(p[1], '1950'); continue   # a level given by hand
        lab = re.match(r'\((\d+[A-Z]?|[a-z]{1,2}|[ivx]+)\)', p)
        g = lab.group(1) if lab else ''
        # as in para_tokens: "(i)", "(v)", "(x)" are letters only straight after "(h)", "(u)", "(w)"; a roman numeral
        # sits under a lettered item before it, else at the item level (a proviso's or Explanation's own list)
        roman = re.fullmatch(r'[ivx]+', g) and not (len(g) == 1 and letter == chr(ord(g) - 1))
        lvl = 0 if not lab or re.fullmatch(r'\d+[A-Z]?', g) else (2 if roman and letter else 1)
        if lvl == 1 and not roman: letter = g
        elif lvl == 0: letter = ''
        out.append(Tok('P', lvl)); out += words(p, '1950')
    return out


def ev_date(row):
    a, d = row[0], row[3]
    if d: return d
    amd = AMD.get(a) if isinstance(a, int) else None
    if amd: return amd.get('wef') or f"{amd['y']}-12-31"
    y = re.search(r'(1[89]\d\d|20\d\d)', str(a))
    return (y.group(1) + '-12-31') if y else '9999-12-31'


def events_of(x):
    ev = []
    for i, r in enumerate(x.get('fh', [])):
        rows = r if r and isinstance(r[0], list) else [r]
        for j, rr in enumerate(rows):
            ev.append(dict(k=i + 1, row=(rr + [''] * 13)[:13], step=j, n=len(rows), src='note'))
    for rr in x.get('fa', []):
        ev.append(dict(k=None, row=(rr + [''] * 13)[:13], step=0, n=1, src='act'))
    for e in ev: e['date'] = ev_date(e['row'])
    return ev


ACTFILL = {}      # unknown piece -> the Act's own words that fill it (found while undoing the Act's change)
FILL_DATE = {}    # unknown piece -> the date its filling text reflects
def para_tokens(paras, src):
    out, letter = [], ''
    for p in paras:
        lab = re.match(r'\((\d+[A-Z]?|[a-z]{1,2}|[ivx]+)\)', p)
        g = lab.group(1) if lab else ''
        # "(i)", "(v)" and "(x)" are letters only straight after "(h)", "(u)" and "(w)"; otherwise sub-clause numbers
        roman = re.fullmatch(r'[ivx]+', g) and not (len(g) == 1 and letter == chr(ord(g) - 1))
        lvl = 0 if not lab or re.fullmatch(r'\d+[A-Z]?', g) else (2 if roman and letter else 1)
        if lvl == 1 and not roman: letter = g
        elif lvl == 0: letter = ''
        out.append(Tok('P', lvl)); out += [Tok('w', w, src) for w in p.split()]
    return out


# Closing words an Act prints as their own paragraph after a list, which the 2008 print runs into the last entry
# (article: the words they start with), each checked against the Act's page image (42nd Amendment, source/acts/042.pdf)
ACT_SPLIT = {'103': ['the question shall be referred for the decision of the President'],
             '192': ['the question shall be referred for the decision of the President'],
             '131A': ['the High Court shall refer the questions', 'the Supreme Court may require the High Court']}
def split_paras(text):
    for w in ACT_SPLIT.get(CUR_ART[0], []):
        text = re.sub(r'(?<=,) (?=' + re.escape(w) + ')', ' \x00', text)
    return [x.strip() for p in text.split('\x00') for x in re.split(SPLIT, p) if x.strip()]


def act_passages(act, art):
    """the passages the Act quotes for this article; a passage holding several articles is cut to this one"""
    import actblocks
    out = []
    for b in actblocks.blocks(act, art):
        t = b['text']
        m = re.search(r'(?:^|[.:;]\s)' + re.escape(art.replace('-', '')) + r'\.\s', t)
        if m and not t.startswith(art.replace('-', '') + '.'):
            t = t[m.start():].lstrip('.:; ')
        t = re.split(r'\s(?:An Act further to amend|B\s?E it enacted|Be it enacted)\b', t)[0]   # the next Act runs on
        if re.match(re.escape(art.replace('-', '')) + r'\.\s', t):
            t = re.sub(r'^\S+\.\s+(?:(?!\()[^.]{3,140}?\.—\s*|(?!\()[^.]{3,140}?[.—]+\s*(?=\())?', '', t)   # the number and any heading (not a clause's own opening words: "(1) If any question arises—")
            nxt = re.search(r'\s\d{1,3}[A-Z]{0,3}\.\s(?=[A-Z][a-z]+[^.]{0,120}?[.—]+\s*\()', t)
            if nxt: t = t[:nxt.start()]
        t = re.sub(r'\b(\d+) (st|nd|rd|th)\b', r'\1\2', t.strip())   # "11 th": a superscript in the print
        if t.count('”') > t.count('“'): t = re.sub(r'([.;:])”\.?$', r'\1', t)   # the Act's closing quotation mark
        # a word the compilation splits ("not withstanding"): joined when the whole is the Constitution's word and the
        # two-word phrase never occurs in it
        t = re.sub(r'\b([a-z]{3,}) ([a-z]{3,})\b', lambda m: (m.group(1) + m.group(2)) if len(m.group(1) + m.group(2)) >= 8 and (m.group(1) + m.group(2)) in VOCAB and (m.group(1) + ' ' + m.group(2)) not in BIGRAMS else m.group(0), t)
        out.append(t)
    return out


FILL_LVL = {}
def own_level(toks, t):
    """the level of the paragraph a word starts, or None if the word does not start one"""
    i = toks.index(t)
    return toks[i - 1].t if i > 0 and toks[i - 1].k == 'P' else None


def same_change(here, j1, j2):
    """passages that one Amendment changed on one day always appear together, so they can share the gap whole"""
    ds = {p.src['date'] if isinstance(p.src, dict) else None for p in here}
    if len(ds) != 1 or None in ds: return None
    return {p: ((j1, j2) if i == 0 else (j2, j2)) for i, p in enumerate(here)}


def split_removals(gap, oms):
    """gap (normalised words) as two or three recorded removals in a row, in order: [(event, word count)], or None"""
    def go(rest, used):
        if not rest: return []
        for e in oms:
            w = [x for t in e['row'][2].split() for x in norm(t)]
            if e not in used and w and rest[:len(w)] == w:
                r = go(rest[len(w):], used + [e])
                if r is not None: return [(e, len(w))] + r
        return None
    r = go(list(gap), [])
    return r if r and len(r) > 1 else None


def split_shared(here, j1, j2, EW, ET):
    """unknown passages side by side share one gap in the older text: give each its own paragraphs, cut where a
    paragraph at the gap's outer level starts ("(21) ... (c) ...", then "(22) ..." in article 366); None if the gap
    does not cut into that many"""
    lvl, start = {}, {}
    cur, first = 0, True
    for t in ET:
        if t.k == 'P': cur = t.t; first = True
        elif t.k == 'w':
            if first: start[id(t)] = cur
            first = False
    idx = [j for j in range(j1, j2) if id(EW[j][1]) in start and (j == j1 or EW[j][1] is not EW[j - 1][1])]
    if not idx or idx[0] != j1: return None
    # first by what each passage is: the note or Act step names its clause ("cls. (2) and (3)", "Explanation to cl. (1)")
    def first_label(p):
        e = p.src if isinstance(p.src, dict) else None
        if not e: return None
        txt = (e['row'][8] or '') + ' ' + (T[CUR_ART[0]]['f'][e['k'] - 1] if e.get('k') and T[CUR_ART[0]].get('f') else '')
        m = re.search(r'\b(Explanation|[Pp]roviso)|\bcl(?:auses?|s?\.)\s*\((\w+)\)', txt)
        return None if not m else ('Explanation' if m.group(1) == 'Explanation' else 'Provided' if m.group(1) else f'({m.group(2)})')
    labs = [first_label(p) for p in here]
    if all(labs):
        cuts, k = [], 0
        for lab in labs:
            hit = next((j for j in idx if j >= k and EW[j][1].t.startswith(lab)), None)
            if hit is None: break
            cuts.append(hit); k = hit + 1
        if len(cuts) == len(here) and cuts[0] == j1:
            return {p: (a, b) for p, a, b in zip(here, cuts, cuts[1:] + [j2])}
    top = min(start[id(EW[j][1])] for j in idx)
    cuts = [j for j in idx if start[id(EW[j][1])] == top]
    if len(cuts) != len(here): return None
    ends = cuts[1:] + [j2]
    return {p: (a, b) for p, a, b in zip(here, cuts, ends)}


def align_fill(content, base):
    """line content (with unknown pieces) up against the Act's passage; every known word must match, bar two tiny
    variants; returns {piece: tokens} or None"""
    K = seq_norm(content); EW = seq_norm(base)
    # each unknown piece is a marker that matches nothing, so the gap lines up exactly where the piece sits
    kw, ph = [], {}
    for w, t in K:
        if w is None: ph[t] = len(kw); kw.append(f'\x00{len(kw)}')
        else: kw.append(w)
    ew = [w for w, _ in EW]
    fill, small = {}, 0
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, kw, ew, autojunk=False).get_opcodes():
        if op == 'equal': continue
        here = [p for p, at in ph.items() if i1 <= at < i2]
        known = sum(1 for i in range(i1, i2) if not kw[i].startswith('\x00'))
        if here and known <= 2:
            if len(here) > 1:
                sp = split_shared(sorted(here, key=lambda p: ph[p]), j1, j2, EW, base) or same_change(here, j1, j2)
                if sp is None: return None
                fill.update(sp); continue
            fill[here[0]] = (j1, j2)
            continue
        if not here and max(i2 - i1, j2 - j1) <= 1 and small < 2: small += 1; continue
        return None
    if set(fill) != set(ph): return None
    for p, (j1, j2) in fill.items():
        if j2 > j1: FILL_LVL[p] = own_level(base, EW[j1][1])
    return {p: ([t for t in base[base.index(EW[j1][1]):base.index(EW[j2 - 1][1]) + 1]] if j2 > j1 else []) for p, (j1, j2) in fill.items()}


def recover(content, e, art):
    """the passage being undone was put in by the Act of event e: fill its unknown pieces from the Act's own words"""
    if not any(t.k == '?' for t in content): return True
    act = e['row'][0]
    if not isinstance(act, int): return False
    ps = act_passages(act, art)
    lab = re.search(r'\((\w+)\)', e['row'][8] or '')
    if lab and any(p_.startswith(lab.group(0)) for p_ in ps):
        # the step names its clause ("clause (26A)"): only that clause's passage, never another this Act also inserted
        ps = [p_ for p_ in ps if p_.startswith(lab.group(0))]
    for t in ps:
        f = align_fill(content, para_tokens(split_paras(t), '1950'))
        if f is not None:
            ACTFILL.update(f)
            for p_ in f: FILL_DATE[p_] = e['date']      # the Act's text already holds every change up to its date
            return True
    return False


def rebuild(n):
    x = T[n]; heads = set(x.get('h') or [])
    ACTFILL.clear(); FILL_DATE.clear(); LABEL.clear(); FILL_LVL.clear()
    paras = [list(p_) for p_ in x.get('p', [])]
    heads = set(heads)
    if paras and re.match(r'^[^()]{0,160}?\.—', re.sub(r'\{\d+\}', '', paras[0][1])):
        cut = re.match(r'^[^()]{0,160}?\.—', paras[0][1])          # a heading printed at the start of the text (371)
        heads |= {int(k) for k in re.findall(r'\{(\d+)\}', cut.group(0))}   # its notes are heading notes
        paras[0][1] = paras[0][1][cut.end():]
    root = parse(paras)
    if x.get('st') and not x.get('p'): root = Node(None, 'root')   # omitted article: nothing printed today
    if len(x.get('p', [])) == 1 and re.match(r'^Articles? [\dA-Z, ]+(and \d+ )?subs\.', x['p'][0][1]) and '(w.e.f.' in x['p'][0][1]:
        root = Node(None, 'root')                                    # only an editorial line: no wording today
    ev = events_of(x)
    for e in ev:      # words an official note leaves unquoted, given by the Act that last wrote them
        ow_ = OMIT_WORDS.get((n, e['k'])) if e['k'] else None
        if isinstance(ow_, list) and ow_ and isinstance(ow_[0], tuple) and e['row'][1] == 'omit':
            e['row'][2] = ''; e['paras'] = ow_                      # a whole clause, paragraph by paragraph: (level, text)
        elif isinstance(ow_, list) and e['row'][1] == 'omit' and not e['row'][2]:
            e['row'][2] = ''; e['each'] = ow_                       # one set of words for each mark, in order
        elif ow_ and e['row'][1] == 'omit' and (not e['row'][2] or ow_.rstrip(',;') == e['row'][2]):
            e['row'][2] = ow_
        elif e['k'] and e['row'][1] == 'omit' and e['row'][2]:
            # the History keeps the words without the comma the note quotes with them ("The words "Tamil Nadu," omitted")
            q = re.search(r'[“"]([^”"]+)[”"]', x['f'][e['k'] - 1])
            if q and q.group(1).rstrip(',;') == e['row'][2] and q.group(1) != e['row'][2]: e['row'][2] = q.group(1)
    # an article cannot change before it exists: a change deemed in force before the article was inserted (the 70th
    # Amendment's change to 239AA, deemed from 21 December 1991, before the 69th's 239AA took effect) comes after it
    ins = [e for e in ev if e['row'][1] in ('ins', 'add') and ((e['k'] in heads and e['step'] == 0 and e['k'] == 1) or (e['k'] is None and (not e['row'][8] or str(e['row'][8]).startswith('a new article'))))]
    first = min((e['date'] for e in ins), default=None)
    for e in ev: e['order'] = max(e['date'], first) if first and e not in ins else e['date']
    # words an Act put in that are printed but not yet in force (168: "Tamil Nadu", 2010) were never part of the text
    # in force: they come out of every earlier version, together with the newest change printed inside them
    for e in ev:
        if e['row'][6] == 1 and e['row'][1] in ('ins', 'add') and e['k'] and list(nodes(root, e['k'])):
            inner = {y.k for pa, i in nodes(root, e['k']) for y in walk(pa.kids[i])}
            ds = [f['date'] for f in ev if f['k'] in inner and f['date']]
            e['pendins'] = True; e['order'] = e['date'] = max(ds) if ds else '9999-12-31'
    # a substitution never brought into force, then replaced by a later Act (270: the 88th Amendment's "articles 268,
    # 268A and 269", replaced in 2016): the words in force before the later change are the ones the first one would
    # have replaced
    for e in ev:
        if e['row'][6] == 2 and e['row'][1] == 'subs' and e['row'][2]:
            for f in ev:
                if f['k'] == e['k'] and f['step'] == e['step'] + 1 and f['row'][1] == 'subs' and f['row'][2]:
                    f['row'][2] = e['row'][2]
    ev.sort(key=lambda e: (e['order'], e not in ins, e['step'], e['row'][1] == 'renum', depth_of(root, e['k']) if e['k'] else 0), reverse=True)
    states = [(None, flat(root), False)]   # (event that ends this state, tokens, unavailable)
    holes = 0; floating = []; deferred = []
    for e in ev:
        a, v, o, d, r, inv, pend, fix, w, nw = e['row'][:10]
        if v in ('see', 'other', 'inv', 'pend', 'undo') or (pend in (1, 2) and not e.get('pendins')): continue
        if isinstance(a, str) and a.startswith('Constitution (Removal of Difficulties) Order'): continue   # "shall have effect as if": no printed words change (371A)
        if e['k'] is not None:
            hits = list(nodes(root, e['k']))
            kinds = {pa.kids[i].kind for pa, i in hits}
            if e['n'] > 1 and kinds == {'om', 'br'}:   # one note marking a removal and a bracket: each step its own mark
                hits = [(pa, i) for pa, i in hits if (pa.kids[i].kind == 'om') == (v == 'omit' and not o)]
            note = x['f'][e['k'] - 1]
            whole_art = re.search(r'\bfor arts?[.,]|for articles?\b', note)
            if not hits and e['k'] in heads and not whole_art and (re.search(r'heading', note, re.I) or re.search(r'["“]', note)):
                continue                                              # only the heading changed; the text did not
            if not hits:
                if e['k'] in heads and v in ('subs',) and not w:      # the whole article replaced (filled from 1950, so
                                                                      # safe even if only the heading changed)
                    recover(flat(root), e, n)
                    root = Node(e['k'], 'root', [Tok('P', 0), Tok('?', 'whole', e)])
                elif e['k'] in heads and v in ('ins', 'add'):
                    recover(flat(root), e, n)
                    root = Node(None, 'root')
                elif e['k'] in heads and v == 'omit':
                    root = Node(e['k'], 'root', [Tok('P', 0), Tok('?', 'whole', e)])
                elif v in ('omit', 'subs', 'renum'):                  # unmarked: what it removed is unknown
                    holes += 1
                elif v in ('ins', 'add') and holes:
                    holes -= 1
                elif v in ('ins', 'add') and first and e['date'] == first and re.search(r'\{' + str(e['k']) + r'\}(?![\[*\s]*\*)(?!\[)', ' '.join(p_[1] for p_ in x['p'])):
                    pass   # a bare mark, in force the day the article was added: part of its first wording (371A)
                else:
                    return None, f"note {e['k']} ({v}, {e['act'] if 'act' in e else a}) is not marked in the text"
            if re.match(r'^Sub-heading', note): continue       # a sub-heading between articles: no article's words change
            if v == 'renum' and re.match(r'^Art\.?\s*\S+\s+re-?numbered as cl', note, re.I):
                v = 'ins'   # the article was given the number "(1)": undoing it removes the number
            elif v == 'renum' and not o:
                m = re.match(r'^(?:Cls?\.|Sub-cl\w*\.?|Clause|Sub-clause)\s*(\(\w+\))', note)
                if m and re.search(r're-?(?:numbered|lettered) as', note): o = m.group(1)
            if v == 'omit' and re.match(r'^(Cls?\.|Sub-cl|Sub-clause|Clauses?|Proviso|Explanation|Para)', note):
                o = ''      # a whole clause omitted: any words the note quotes are not that clause's text
            if e['step'] < e['n'] - 1 and nw:
                # an earlier step of a multi-step note changed only its own words inside the passage
                done = False
                for parent, i in hits:
                    seq = flat(parent.kids[i]); tgt = nw.split()
                    pos = [j for j in range(len(seq)) if [t.t if t.k == 'w' else None for t in seq[j:j + len(tgt)]] == tgt]
                    if len(pos) == 1 and len(seq) > len(tgt):
                        j = pos[0]
                        rep = [] if v in ('ins', 'add') else words(o, e) if o else [Tok('?', 'gap', e)]
                        parent.kids[i] = Node(e['k'], 'br', seq[:j] + rep + seq[j + len(tgt):]); done = True
                if done:
                    states.append((e, flat(root), holes > 0)); continue
            if v == 'subs' and o and isinstance(a, int):
                import actblocks
                newws = [b['text'] for b in actblocks.blocks(a, n) if b.get('words')]
                done = False
                for parent, i in hits:
                    seq_ = flat(parent.kids[i])
                    cw, owner = [], []                                # normalised words, and the token each came from
                    for ti, t in enumerate(seq_):
                        if t.k == 'w':
                            for xx in norm(t.t): cw.append(xx); owner.append(ti)
                    if any(norm(nw_) == cw for nw_ in newws): continue     # the bracket is exactly the Act's new words
                    for nw_ in newws:
                        g = norm(nw_)
                        if g == cw or not g: continue
                        at = [k for k in range(len(cw) - len(g) + 1) if cw[k:k + len(g)] == g]
                        if len(at) == 1 and len(cw) > len(g):
                            t0, t1 = owner[at[0]], owner[at[0] + len(g) - 1]
                            if owner[at[0] - 1:at[0]] == [t0] or owner[at[0] + len(g):at[0] + len(g) + 1] == [t1]: continue   # cuts a word
                            # tokens before and after keep their place, nested markers included
                            parent.kids[i] = Node(e['k'], 'br', seq_[:t0] + words(o, e) + seq_[t1 + 1:]); done = True; break
                if done:
                    states.append((e, flat(root), holes > 0)); continue
            for h_, (parent, i) in enumerate(hits):
                if e.get('each') and len(e['each']) == len(hits):
                    parent.kids[i] = Node(e['k'], 'br', words(e['each'][h_], e)); continue
                if e.get('paras') and v == 'omit':
                    new = words(e['paras'][0][1], e)
                    for lv_, t_ in e['paras'][1:]: new += [Tok('P', lv_)] + words(t_, e)
                    parent.kids[i] = Node(e['k'], 'br', new); continue
                if v == 'renum' and o:
                    seq_ = flat(parent.kids[i])
                    fw = next((t for t in seq_ if t.k == 'w'), None)
                    tg = re.search(r'became (?:clause|sub-clause|paragraph) (\(\w+\))', w or '')
                    if tg and fw is not None and re.match(r'\(\w+\)', fw.t) and not fw.t.startswith(tg.group(1)): continue   # another clause under the same note (352's clause (5))
                    if fw is not None and re.match(r'\(\w+\)', fw.t) and len([t for t in seq_ if t.k == 'w']) > 1:
                        fw.t = re.sub(r'^\(\w+\)', o, fw.t)          # only the clause number changes back, in place
                        continue
                if v in ('ins', 'add'): new = []
                elif v in ('subs', 'omit', 'renum'): new = words(o, e) if o else [Tok('?', 'gap', e)]
                else: return None, f"note {e['k']}: cannot undo a change of kind {v}"
                if v in ('ins', 'add', 'subs'): recover(flat(parent.kids[i]), e, n)
                old = parent.kids[i]
                if new and new[0].k == '?' and re.match(r'^Proviso', note):
                    seq_, pos_ = flat_at(root, old)
                    LABEL[new[0]] = 'proviso:' + (clause_before(seq_, pos_) or '')
                elif new and new[0].k == '?':
                    lab = getattr(old, 'label', None)
                    if not lab:
                        fw = next((t.t for t in flat(old) if t.k == 'w'), '')
                        mm = re.match(r'\((\w+)\)', fw); lab = mm.group(1) if mm else None
                    if lab: LABEL[new[0]] = lab
                parent.kids[i] = Node(e['k'], 'br', new)
        else:
            seq = flat(root)
            if w in ('the heading', 'the marginal heading'): continue
            whole = not w or w.startswith('a new article') or w.startswith('the original article')
            if v in ('ins', 'add') and whole: recover(seq, e, n); root = Node(None, 'root')
            elif v in ('omit', 'subs') and whole and not o:
                if v == 'subs': recover(seq, e, n)
                root = Node(None, 'root', [Tok('P', 0), Tok('?', 'whole', e)])
            elif (lambda pm: pm and any(LABEL.get(t) == 'proviso:' + pm.group(1) for t in seq))(re.search(r'proviso (?:to|at the end of|after) clause \((\w+)\)', w or '')) and v in ('ins', 'add', 'subs'):
                key = 'proviso:' + re.search(r'proviso (?:to|at the end of|after) clause \((\w+)\)', w).group(1)
                pieces = [t for t in seq if t.k == '?' and LABEL.get(t) == key]
                prov = [t for t in (act_passages(a, n) if isinstance(a, int) else []) if t.startswith('Provided')]
                if len(pieces) != 1 or len(prov) != 1: return None, f"the {a} Amendment's proviso to clause ({key[8:]}) cannot be matched"
                t = pieces[0]; ACTFILL[t] = para_tokens(split_paras(prov[0]), '1950'); FILL_DATE[t] = e['date']
                if v == 'subs':                              # the proviso it replaced: unknown for now, same place
                    nt = Tok('?', 'gap', e); LABEL[nt] = key
                    for nd in [root] + list(walk(root)):
                        nd.kids = [nt if y is t else y for y in nd.kids]
                else:
                    drop(root, lambda y: y is t)
            elif v in ('ins', 'add') and (lambda labs: labs and all(any(LABEL.get(t) == l for t in seq) for l in labs))(re.findall(r'\((\w+)\)', re.sub(r'.* of clause \(\w+\)$', lambda m_: m_.group(0).rsplit(' of clause', 1)[0], w or ''))):
                # the unknown pieces standing under these letters are exactly what this Act inserted
                labs = re.findall(r'\((\w+)\)', (w or '').rsplit(' of clause', 1)[0])
                parts = {}
                if nw:
                    for mm in re.finditer(r'\((\w+)\)\s*([^()]*?)(?=\s*\(\w+\)\s|$)', nw):
                        parts[mm.group(1)] = f'({mm.group(1)}) ' + mm.group(2).strip()
                for t in [t for t in seq if t.k == '?' and LABEL.get(t) in labs]:
                    txt = parts.get(LABEL[t])
                    if txt is None:
                        ps = [p_ for p_ in (act_passages(a, n) if isinstance(a, int) else []) if p_.startswith(f'({LABEL[t]})')]
                        txt = ps[0] if len(ps) == 1 else None
                    if txt is None: return None, f"the {a} Amendment's entry ({LABEL[t]}) is not in its text"
                    ACTFILL[t] = para_tokens(split_paras(txt), '1950'); FILL_DATE[t] = e['date']
                drop(root, lambda t: t.k == '?' and LABEL.get(t) in labs)
            elif nw and any(t.k == '?' for t in seq) and not [i for i in range(len(seq)) if same_words(seq[i:i + len(nw.split())], nw.split())]:
                deferred.append(e)            # inside a passage later replaced wholesale: applied forward onto its 1950 words
            elif not nw and not (v == 'omit' and o) and any(t.k == '?' for t in seq):
                deferred.append(e)            # no words to apply: the versions it affects will be marked not available
            elif nw:
                tgt = nw.split()
                pos = [i for i in range(len(seq)) if same_words(seq[i:i + len(tgt)], tgt)]
                many = re.search(r'\bboth\b|wherever', w or '') and len(pos) == 2
                if many:                           # "in both the provisos": every occurrence changes
                    reps = {i: ([] if v in ('ins', 'add') else (words(o, e) if o else [Tok('?', 'gap', e)])) for i in pos}
                    if not all(splice(root, seq[i], len(tgt), reps[i]) for i in reversed(pos)):
                        return None, f"the {a} Amendment's change in {w} cannot be undone in place"
                    states.append((e, flat(root), holes > 0)); continue
                if len(pos) != 1: return None, f"the {a} Amendment's new words \"{nw}\" are found {len(pos)} times"
                i = pos[0]
                rep = [] if v in ('ins', 'add') else (words(o, e) if o else [Tok('?', 'gap', e)])
                last = seq[i + len(tgt) - 1]      # "Tamil Nadu," became "Madras": the comma that followed stays
                if rep and rep[-1].k == 'w' and last.k == 'w' and last.t != tgt[-1] and last.t.startswith(tgt[-1].rstrip('.;:,')) and not re.search(r'[.;:,]$', rep[-1].t):
                    rep[-1].t += last.t[len(tgt[-1].rstrip('.;:,')):]
                if not splice(root, seq[i], len(tgt), rep):
                    root = Node(None, 'root', seq[:i] + rep + seq[i + len(tgt):])
            elif v in ('omit', 'renum') and not o and re.search(r'\((\w+)\)', w or '') and not any(t.k == '?' for t in seq):
                target = re.findall(r'\((\w+)\)', w)[0]
                sc = scope(seq, w); lo, hi = sc if sc else (0, len(seq))
                part = seq[lo:hi]; P = paras_idx(part)
                if v == 'renum':
                    new_ = re.search(r're-?(?:numbered|lettered) as (?:sub-)?clause \((\w+)\)', fix or '', re.I)
                    hit = [i for i, p_ in enumerate(P) if new_ and p_[3] == new_.group(1)]
                    if len(hit) != 1: return None, f"the {a} Amendment's relettering in {w} cannot be undone"
                    wi = next(i for i in range(P[hit[0]][0], P[hit[0]][1]) if part[i].k == 'w')
                    part[wi].t = part[wi].t.replace(f'({new_.group(1)})', f'({target})', 1)
                else:
                    kind = lab_key(target)[0]
                    sib = [i for i, p_ in enumerate(P) if p_[3] and lab_key(p_[3])[0] == kind and lab_key(p_[3]) < lab_key(target)]
                    if not sib: return None, f"the {a} Amendment's omission of {w} cannot be placed"
                    s0, s1 = subtree(P, sib[-1]); lvl = part[P[sib[-1]][0]].t if part[P[sib[-1]][0]].k == 'P' else 1
                    ph_ = Tok('?', 'gap', e)
                    part = part[:s1] + [Tok('P', lvl), ph_] + part[s1:]
                root = Node(None, 'root', seq[:lo] + part + seq[hi:])
            elif v == 'omit' and o and any(t.k == '?' for t in seq):
                deferred.append(e)            # inside a passage later replaced wholesale: applied forward
            elif v == 'omit' and o:
                floating.append(e)            # placed by the 1950 check
            else:
                return None, f"a change by the {a} Amendment (s. {e['row'][11]}: {v} {w}) gives no words to place it"
        states.append((e, flat(root), holes > 0))
    if holes: return None, 'a change whose wording no note or Act records is never undone'
    return (states, floating, deferred), None


def check(n, toks, floating, base=None):
    """line the oldest state up with 1950 (or, for an article added later, with the text its Act inserted);
    returns fixes keyed by token identity"""
    if base is None and n not in E1950: raise ValueError('not in the 1950 text')
    ET = e_tokens(n, base); EW = seq_norm(ET); K = seq_norm(toks)
    # each unknown piece is a marker that matches nothing, so its gap lines up exactly where it sits
    kw, kt, ph = [], [], {}
    for w, t in K:
        if w is None: ph[t] = len(kw); kw.append(f'\x00{len(kw)}'); kt.append(t)
        else: kw.append(w); kt.append(t)
    ew = [w for w, _ in EW]
    fill, prefer, restore, printing = {}, {}, [], []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, kw, ew, autojunk=False).get_opcodes():
        if op == 'equal':
            # a note quotes the words with other capitals ("Unity of the Nation"): the text's own capitals are used
            for i_, j_ in zip(range(i1, i2), range(j1, j2)):
                kt_, et_ = kt[i_], EW[j_][1]
                if isinstance(kt_.src, dict) and kt_.t != et_.t and kt_.t.lower() == et_.t.lower() and kt_ not in prefer: prefer[kt_] = [et_]
            continue
        here = [p for p, at in ph.items() if i1 <= at < i2]
        etoks = list(dict.fromkeys(t for _, t in EW[j1:j2]))
        if here:
            known = sum(1 for i in range(i1, i2) if not kw[i].startswith('\x00'))
            sides = [ph[p] for p in here]
            if len(here) > 1 and max(sides) - min(sides) != len(here) - 1:
                raise ValueError(f'two unknown passages meet near "{" ".join(ew[max(0, j1 - 4):j1 + 4])}"')
            if known > 3: raise ValueError(f'{known} rebuilt words do not match near "{" ".join(w for w in kw[i1:i1 + 6] if not w.startswith(chr(0)))}"')
            if len(here) > 1:                               # side by side: each takes its own paragraphs
                SIDE[0] += 1
                sp = split_shared(sorted(here, key=lambda p: ph[p]), j1, j2, EW, ET) or same_change(here, j1, j2)
                if sp is None: raise ValueError(f'two unknown passages share one gap near "{" ".join(ew[max(0, j1 - 4):j1 + 4])}"')
                fill.update(sp); continue
            fill[here[0]] = (j1, j2)
            continue
        SMALL = {'the', 'a', 'an', 'of', 'and', 'or', 'in', 'to'}
        if i1 == i2 and 0 < i1 < len(kt) and kt[i1 - 1].src is not None and kt[i1 - 1].src is kt[i1].src and j2 - j1 == 1 and ew[j1] in SMALL:
            prefer[kt[i1 - 1]] = [kt[i1 - 1]] + etoks; continue       # "or Rajpramukh" quoted, "or the Rajpramukh" printed
        src = {kt[i].src is None for i in range(i1, i2)}
        similar = i2 > i1 and j2 > j1 and difflib.SequenceMatcher(None, kw[i1:i2], ew[j1:j2]).ratio() >= 0.5
        if i1 == i2:
            fl = [e for e in floating if norm(e['row'][2]) == ew[j1:j2]]
            om = [e for e in events_of(T[n]) if e['row'][1] == 'omit' and e['row'][2] and norm(e['row'][2]) == ew[j1:j2]]
            if fl or om:
                restore.append(((fl or om)[0], kt[i1 - 1] if i1 else None, kt[i1] if i1 < len(kt) else None, etoks)); continue
            # two removals side by side, each recorded with its words (239A: "Himachal Pradesh" in 1971, then "Manipur,
            # Tripura," in 1972): each comes back, in the text's order, in the versions before its own removal
            oms = [e for e in floating + events_of(T[n]) if e['row'][1] == 'omit' and e['row'][2]]
            parts = split_removals(ew[j1:j2], oms)
            if parts:
                k0 = j1
                for e_, ln in parts:
                    restore.append((e_, kt[i1 - 1] if i1 else None, kt[i1] if i1 < len(kt) else None, list(dict.fromkeys(t for _, t in EW[k0:k0 + ln]))))
                    k0 += ln
                continue
        def act_confirms(ours=False):
            """the Act that made the change quotes the old words the way the 1950 text has them (or, with ours=True,
            the way our restored words have them)"""
            evs = {id(kt[i].src): kt[i].src for i in range(max(0, i1 - 1), min(len(kt), i2 + 1)) if isinstance(kt[i].src, dict)}
            if len(evs) != 1: return False
            e = list(evs.values())[0]
            act = e['row'][0]
            if not isinstance(act, int) or not act_words(act): return False
            lo = i1; hi = i2
            while lo > 0 and kt[lo - 1].src is e: lo -= 1
            while hi < len(kt) and kt[hi].src is e: hi += 1
            phrase = kw[lo:hi] if ours else kw[lo:i1] + ew[j1:j2] + kw[i2:hi]
            aw = act_words(act)
            return len(phrase) >= 2 and any(aw[k:k + len(phrase)] == phrase for k in range(len(aw) - len(phrase) + 1))
        abbrev = i2 - i1 == j2 - j1 and all(a in ('art', 'arts', 'cl', 'cls') or difflib.SequenceMatcher(None, a, b).ratio() >= 0.75 for a, b in zip(kw[i1:i2], ew[j1:j2]))
        if i1 == i2 and 0 < i1 < len(kt) and kt[i1 - 1].src is not None and kt[i1 - 1].src is kt[i1].src and act_confirms():
            prefer[kt[i1 - 1]] = [kt[i1 - 1]] + etoks; continue
        if src == {False} and act_confirms(ours=True) and not act_confirms():
            printing.append((' '.join(kw[i1:i2]), ' '.join(ew[j1:j2]))); continue   # the Act quotes it as we restored it
        if src == {False} and ((max(i2 - i1, j2 - j1) <= 4 and (similar or abbrev)) or act_confirms()):   # a note's loose quotation: 1950 wins
            for i in range(i1, i2): prefer[kt[i]] = None
            prefer[kt[i1]] = etoks; continue
        if src == {True} and ''.join(kw[i1:i2]) == ''.join(ew[j1:j2]):
            printing.append((' '.join(kw[i1:i2]), ' '.join(ew[j1:j2]))); continue   # only spacing differs ("d i", "2 a")
        if src == {True} and i2 - i1 == j2 - j1 and i2 - i1 <= 2 and all(difflib.SequenceMatcher(None, a, b).ratio() >= 0.75 for a, b in zip(kw[i1:i2], ew[j1:j2])):
            printing.append((' '.join(kw[i1:i2]), ' '.join(ew[j1:j2]))); continue   # a spelling variant: today's wording stays
        if base is not None and src == {True} and i2 - i1 > j2 - j1 and CUR_ACT[0] and act_words(CUR_ACT[0]):
            aw = act_words(CUR_ACT[0]); g = kw[i1:i2]
            if any(aw[k:k + len(g)] == g for k in range(len(aw) - len(g) + 1)):
                printing.append((' '.join(kw[i1:i2]), ' '.join(ew[j1:j2]))); continue   # the compilation dropped these words
        if base is not None and i1 == i2 and 0 < i1 < len(kt) and kt[i1 - 1].src is None and kt[i1].src is None and j2 - j1 <= 2:
            printing.append(('', ' '.join(ew[j1:j2]))); continue      # a word or two more in the compilation's Act text
        if base is not None and src == {True} and max(i2 - i1, j2 - j1) <= 2:
            printing.append((' '.join(kw[i1:i2]), ' '.join(ew[j1:j2]))); continue   # the compilation's misprint in an Act ("compassion of")
        raise ValueError(f'differs from the 1950 text: "{" ".join(kw[max(0, i1 - 3):i2 + 3])}" against "{" ".join(ew[max(0, j1 - 3):j2 + 3])}"')
    for p in ph:
        if p not in fill: raise ValueError('an unknown passage lines up with nothing in the 1950 text')
    fills = {p: [t for t in ET[ET.index(EW[j1][1]):ET.index(EW[j2 - 1][1]) + 1]] if j2 > j1 else [] for p, (j1, j2) in fill.items()}
    for p, (j1, j2) in fill.items():
        if j2 > j1: FILL_LVL[p] = own_level(ET, EW[j1][1])
    return fills, prefer, restore, printing


def find_words(toks, target):
    """positions where the normalised words of target start, among the word tokens of toks"""
    tw = [(i, x) for i, t in enumerate(toks) if t.k == 'w' for x in norm(t.t)]
    g = [x for x in norm(target)]
    return [tw[i][0] for i in range(len(tw) - len(g) + 1) if [x for _, x in tw[i:i + len(g)]] == g and (i == 0 or tw[i - 1][0] != tw[i][0])], len(g), tw


def paras_idx(region):
    """the paragraphs of a passage: (start, end, level, label)"""
    if not region: return []
    starts = [i for i, t in enumerate(region) if t.k == 'P']
    if not starts or starts[0] != 0: starts = [0] + starts      # a passage can start mid-paragraph
    out = []
    for k, st in enumerate(starts):
        end = starts[k + 1] if k + 1 < len(starts) else len(region)
        first = next((t.t for t in region[st:end] if t.k == 'w'), '')
        m = re.match(r'\((\w+)\)', first)
        out.append((st, end, region[st].t if region[st].k == 'P' else 0, m.group(1) if m else ''))
    return out


def lab_key(l):
    m = re.fullmatch(r'(\d+)([A-Z]*)', l)
    if m: return (0, int(m.group(1)), m.group(2))
    if re.fullmatch(r'[ivx]+', l) and l not in ('i', 'v', 'x'): return (2, l)
    return (1, len(l), l)


def subtree(P, i):
    """paragraph i and the paragraphs under it (until the next one of the same kind of label)"""
    kind = lab_key(P[i][3])[0] if P[i][3] else None
    j = i + 1
    while j < len(P) and not (P[j][3] and lab_key(P[j][3])[0] == kind) and not (kind == 1 and P[j][3] and lab_key(P[j][3])[0] == 0):
        j += 1
    return P[i][0], (P[j][0] if j < len(P) else P[-1][1])


def scope(region, w):
    """the slice of the passage the place names ("in clause (2)" -> clause (2) and what sits under it)"""
    m = re.search(r'(?:of|in|to) clause \((\w+)\)|^in clause \((\w+)\)|^clause \((\w+)\),', w or '')
    lab = next((g for g in (m.groups() if m else []) if g), None)
    if not lab: return 0, len(region)
    P = paras_idx(region)
    hit = [i for i, p in enumerate(P) if p[3] == lab]
    if not hit: return 0, len(region)        # the passage holds only part of that clause
    if len(hit) != 1: return None
    return subtree(P, hit[0])


SIDE = [0]
CUR_ART = ['']
CUR_ACT = [None]
def apply_forward(region, e):
    """apply one deferred change to a passage's earlier words; returns the new tokens, or None if it cannot be placed"""
    a, v, o, d, r, inv, pend, fix, w, nw = e['row'][:10]
    sc = scope(region, w)
    if sc is None: return None
    lo, hi = sc; part = region[lo:hi]
    if v in ('subs', 'omit', 'renum') and o and not (v == 'omit' and w == 'the clause number'):
        pos, ln, tw = find_words(part, o)
        if len(pos) != 1: return None
        i = pos[0]; idx = [j for j, _ in tw]; k = idx.index(i)
        end = idx[k + ln - 1]
        new = words(nw, e) if v != 'omit' else []
        # punctuation printed on the last replaced word but outside the quoted words ("Assam;" for "... Assam") stays
        tail = re.search(r'[;:,.]+$', part[end].t) if part[end].k == 'w' else None
        if tail and new and not re.search(r'[;:,.]$', o.strip()) and not re.search(r'[;:,.]$', new[-1].t):
            new[-1].t += tail.group()
        part = part[:i] + new + part[end + 1:]
        return region[:lo] + part + region[hi:]
    m = re.search(r'after the words? [“"]([^”"]+)[”"]', w or '')
    if v in ('ins', 'add') and nw and m:
        pos, ln, tw = find_words(part, m.group(1))
        if len(pos) != 1: return None
        i = pos[0]; idx = [j for j, _ in tw]; end = idx[idx.index(i) + ln - 1]
        part = part[:end + 1] + words(nw, e) + part[end + 1:]
        return region[:lo] + part + region[hi:]
    if v == 'omit' and w == 'the clause number' and o:               # "Omit '(1)'": the article's clause number goes
        first = next((i for i, t in enumerate(region) if t.k == 'w'), None)
        if first is None or region[first].t != o: return None
        return region[:first] + region[first + 1:]
    # a proviso put at the end of a clause: the Act's "Provided that ..." passage goes after that clause
    pm = re.search(r'proviso (?:at the end of|after|to) clause \((\w+)\)', w or '')
    if v in ('ins', 'add') and pm and isinstance(a, int):
        P = paras_idx(region); hit = [i for i, p in enumerate(P) if p[3] == pm.group(1)]
        prov = [t for t in act_passages(a, CUR_ART[0]) if t.startswith('Provided')]
        if len(hit) != 1 or len(prov) != 1: return None
        s0, s1 = subtree(P, hit[0])
        return region[:s1] + para_tokens(split_paras(prov[0]), e) + region[s1:]
    # clause-level changes, by the clause's number
    labs = re.findall(r'\((\w+)\)', w or '')
    if not labs: return None
    target = labs[0]                                                 # "sub-clause (g) of clause (1)" -> (g)
    P = paras_idx(region)
    if v == 'renum':
        new = re.search(r're-?(?:numbered|lettered) as (?:sub-)?clause \((\w+)\)', fix or '', re.I)
        hit = [i for i, p in enumerate(P) if p[3] == target]
        if not new or len(hit) != 1: return None
        st = P[hit[0]][0]; wi = next(i for i in range(st, P[hit[0]][1]) if region[i].k == 'w')
        tok = Tok('w', region[wi].t.replace(f'({target})', f'({new.group(1)})', 1), e)
        return region[:wi] + [tok] + region[wi + 1:]
    if v == 'omit':
        hit = [i for i, p in enumerate(P) if p[3] == target]
        if len(hit) != 1: return None
        s0, s1 = subtree(P, hit[0])
        return region[:s0] + region[s1:]
    if not isinstance(a, int): return None
    blocks = [para_tokens(split_paras(t), e) for t in act_passages(a, CUR_ART[0])]
    blocks = [b for b in blocks if paras_idx(b) and paras_idx(b)[0][3] == target]
    if len(blocks) != 1: return None
    blk = blocks[0]
    if v == 'subs':
        hit = [i for i, p in enumerate(P) if p[3] == target]
        if len(hit) != 1: return None
        s0, s1 = subtree(P, hit[0])
        return region[:s0] + blk + region[s1:]
    if v in ('ins', 'add'):
        kind = lab_key(target)[0]
        sib = [i for i, p in enumerate(P) if p[3] and lab_key(p[3])[0] == kind and lab_key(p[3]) < lab_key(target)]
        if not sib: return None
        s0, s1 = subtree(P, sib[-1])
        return region[:s1] + blk + region[s1:]
    return None


WHY = []
def render(toks, frm, e_of_state, fills, prefer, restore, deferred):
    out = list(toks); offs = collections.Counter()
    for ev, a, b, et in restore:   # put back words a recorded omission removed, where the edition does not mark them
        if e_of_state is not None and e_of_state['date'] <= ev['date']:
            ia = out.index(a) if a in out else -1
            k = ia + 1 + offs[id(a)]      # after any words already put back at the same place
            if a is None or (ia >= 0 and (b is None or (k < len(out) and out[k] is b))):
                out[k:k] = et; offs[id(a)] += len(et)
            else:
                WHY.append('words an omission removed cannot be placed'); return None
    phs = [t for t in out if t.k == '?']
    regions = {}
    for t in phs:
        if t not in fills:
            ev = t.src
            WHY.append(f"the wording the {ev['row'][0] if isinstance(ev, dict) else '?'} Amendment put in is not recorded"); return None
        regions[t] = list(fills[t])
    for e in sorted((e for e in deferred if e['date'] <= frm), key=lambda e: e['date']):
        # only passages that a later change replaced wholesale can still hold the words this change touched
        later = [t for t in phs if isinstance(t.src, dict) and t.src['date'] > e['date'] and FILL_DATE.get(t, '0000') < e['date']]
        if not later: continue
        done = 0
        for t in later:
            if True:
                r = apply_forward(regions[t], e)
                if r is not None: regions[t] = r; done += 1
        if done != 1:                 # cannot be placed in exactly one passage: this version is not available
            WHY.append(f"the {e['row'][0]} Amendment's change ({e['row'][1]} {e['row'][8]}) cannot be applied to the 1950 wording"); return None
    res = []
    for t in out:
        if t.k == '?':
            reg = regions[t]
            # a whole paragraph filled from another print, whose levels count differently (article 366 numbers its
            # definitions one level in): its paragraphs keep their places relative to the one it stands in
            if reg and res and res[-1].k == 'P' and FILL_LVL.get(t) is not None and res[-1].t != FILL_LVL[t]:
                d = res[-1].t - FILL_LVL[t]
                reg = [Tok('P', max(0, x.t + d)) if x.k == 'P' else x for x in reg]
            res += reg
        elif t in prefer:
            if prefer[t]: res += prefer[t]
        else: res.append(t)
    return res


def paras_of(res, today_words, today_ids):
    vt = [t for t in res if t.k == 'w']; vw = [t.t for t in vt]
    diff, later = set(), {}
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [' '.join(norm(w)) for w in vw], [' '.join(norm(w)) for w in today_words], autojunk=False).get_opcodes():
        if op != 'equal': diff.update(range(i1, i2))
        # words today's text has that this version lacks, with nothing here in their place: shown as a caret
        if op == 'insert' and any(re.search(r'\w', w) for w in today_words[j1:j2]):
            later[i1] = re.sub(r'(?:\s*\((?:\d+[A-Z]*|[a-z]{1,4})\))+$', '', re.sub(r'\s+', ' ', ' '.join(today_words[j1:j2]))).strip(' ,;:')   # not a dangling clause number ("... goods; (26B)")
    # a word is marked if it differs from today's text (the banner says so): a restored word that reads the same as today's
    # in the same place ("of the Nation" in the Preamble) is not
    changed = {i for i, t in enumerate(vt) if id(t) not in today_ids and i in diff}
    paras, wi = [], 0
    for t in res:
        if t.k == 'P': paras.append([t.t, []]); continue
        if t.k != 'w': continue
        if not paras: paras.append([0, []])
        if wi in later and wi: paras[-1][1].append([later.pop(wi), 2])   # run kind 2: words added later, before this word
        ch = 1 if wi in changed else 0; wi += 1
        runs = paras[-1][1]
        glue = re.fullmatch(r'[.,;:)\]’”]+', t.t) is not None or t.g
        if runs and runs[-1][1] != 2 and (runs[-1][1] == ch or glue): runs[-1][0] += ('' if glue else ' ') + t.t
        else: runs.append([t.t, ch])
    if len(vt) in later and paras: paras[-1][1].append([later.pop(len(vt)), 2])   # added at the very end
    for p in paras:                      # a semicolon left beside a removed clause's own: "articles; ;"
        for r in p[1]:
            if r[1] != 2: r[0] = re.sub(r';\s*;', ';', r[0])
        for a_, b_ in zip(p[1], p[1][1:]):
            if a_[0].endswith(';') and b_[0].startswith(';') and b_[1] != 2: b_[0] = b_[0][1:].lstrip()
        p[1] = [r for r in p[1] if r[0]]
    paras = [p for p in paras if not all(r[1] == 2 or re.fullmatch(r'[;.,:\s]*', r[0]) for r in p[1])]   # a lone ";" left by a removed bracket
    return [p for p in paras if p[1]]


LS_PAGES = {int(k): v for k, v in json.load(open('data/ls_act_pages.json')).items()}
_LS_LINES = {}
VOCAB = {w.lower().strip('.,;:()“”"') for x in T.values() for _, s_ in x.get('p', []) for w in re.sub(r'\{\d+\}|\[|\]|\*', ' ', s_).split()}
_TODAY = ' '.join(re.sub(r'\{\d+\}|\[|\]|\*|[.,;:()“”"]', ' ', s_).lower() for x in T.values() for _, s_ in x.get('p', [])).split()
BIGRAMS = {a + ' ' + b for a, b in zip(_TODAY, _TODAY[1:])}
def act_article_text(act, art):
    """the text of article art as the Act inserted it (Acts 1 to 94, from the Lok Sabha compilation's digital text),
    as paragraphs; None if it cannot be found cleanly"""
    if (act, art) in ACT_TEXT: return list(ACT_TEXT[(act, art)])
    if act not in LS_PAGES: return None
    import make_1950
    if act not in _LS_LINES:
        end = LS_PAGES.get(act + 1, LS_PAGES[act] + 40)
        _LS_LINES[act] = [t for p in range(LS_PAGES[act], end + 1) for _, t in make_1950.page_lines(p)
                          if not (t.isupper() and len(t) > 3) and not re.match(r'^(PART|CHAPTER)\b', t)
                          and not re.fullmatch(r'[IVXLC]+', t.strip())]          # the next Act's number above its title
    text = ''
    for t in _LS_LINES[act]:   # join lines; keep a line-end hyphen unless the joined word is a real word
        if text.endswith('-'):
            a_ = re.search(r'(\S+)-$', text).group(1); b_ = t.split(' ')[0]
            text = text[:-1] + ('' if (a_ + b_).lower().strip('.,;:') in VOCAB else '-') + t
        else: text = (text + '\n' + t) if text else t
    text = re.sub(r'\b(\d{2,3})[ -]([A-Z]{1,3})\.', r'\1\2.', text)         # "243 B." and "243-O." -> "243B.", "243O."
    import actblocks
    text = actblocks.fix_act(act, text)
    num = art.replace('-', '')
    m = [x for x in re.finditer(r'(?:^|\n)[“"‘\']?' + re.escape(num) + r'\.\s', text)]
    if len(m) != 1: return None
    rest = text[m[0].end():]
    # it ends where the next article or section of the Act starts a line, or at its closing quotation mark
    end = re.search(r'\n[“"‘\']?\d{1,3}[A-Z]{0,3}\.\s|[.;:][”’"\']\.?[”’"\']?(?=\s|$)', rest)
    body = rest[:end.start() + (1 if end.group(0)[:1] in '.;:' else 0)] if end else rest
    body = body.replace('\n', ' ')
    body = re.split(r'\s(?:An Act further to amend|B\s?E it enacted|Be it enacted)\b', body)[0]   # the next Act runs on
    body = re.sub(r'^[^.()]{3,140}?\.—\s*', '', body.strip())                                # a heading printed inline
    body = re.sub(r'^[^.]{3,120}\.—\s*', '', body)                            # a heading printed inline ("Saving of laws ....—")
    return split_paras(body.strip()) or None


ACT_WORDS = {}
def act_match(act, toks):
    """share of the inserted words found, in order, in the Act's text (marginal notes may interleave)"""
    if act not in ACT_WORDS:
        f = f'source/acts/text_ls/{act:03d}.txt' if os.path.exists(f'source/acts/text_ls/{act:03d}.txt') else f'source/acts/text/{act:03d}.txt'
        raw = re.sub(r'(\w)-\s*\n\s*(\w)', r'\1\2', open(f).read())   # rejoin words split at a line end
        ACT_WORDS[act] = [x for w in raw.split() for x in norm(w)]
    aw = ACT_WORDS[act]; vw = [x for t in toks if t.k == 'w' for x in norm(t.t)]
    if not vw: return 0
    blocks = difflib.SequenceMatcher(None, vw, aw, autojunk=False).get_matching_blocks()
    return sum(b.size for b in blocks) / len(vw)


def day_before(d):
    return (datetime.date.fromisoformat(d) - datetime.timedelta(days=1)).isoformat()


# Articles added by an Amendment that was never brought into force and later removed: the text it added, printed from the
# Act's date until its removal, shown with a note (article, Act, the Act's date)
# Words an official note's omission does not quote, from the Act that put them there (article, note): article 240's
# entry (d), omitted in 2020, as the Goa, Daman and Diu Reorganisation Act, 1987, s. 63(e)(i) wrote it. The edition
# prints the whole entry's place in the bracket ("[(d) **** ;]"), so the whole entry comes back
OMIT_WORDS = {('240', 4): '(d) Daman and Diu;',
              # 352's clause (5), which the 38th Amendment, s. 5, inserted with clause (4) and the 44th omitted (note 5
              # says only "cl. (5) omitted"): the 38th Amendment's words (source/acts/038.pdf, page 2), paragraph by paragraph
              ('352', 5): [(0, '(5) Notwithstanding anything in this Constitution,—'),
                           (1, '(a) the satisfaction of the President mentioned in clause (1) and clause (3) shall be final and conclusive and shall not be questioned in any court on any ground;'),
                           (1, '(b) subject to the provisions of clause (2), neither the Supreme Court nor any other court shall have jurisdiction to entertain any question, on any ground, regarding the validity of—'),
                           (2, '(i) a declaration made by Proclamation by the President to the effect stated in clause (1); or'),
                           (2, '(ii) the continued operation of such Proclamation.')],
              # 217's note 5 marks two places: the word "or" after sub-clause (b), and sub-clause (c) (42nd Amendment, s. 36)
              ('217', 5): ['or', '(c) is, in the opinion of the President, a distinguished jurist.'],
              # 168's note 3 quotes "Bombay" without the comma that followed it in the list (the 1950 text: "Bihar,
              # Bombay, Madras"); the edition took the comma out with the word
              ('168', 3): 'Bombay,'}
# An article as its Act put it in, transcribed from the Gazette page image where the 2008 print is wrong or deeply
# nested, with each paragraph's level: (act, article): [(level, text)]
ACT_TEXT = {
    # the 39th Amendment, s. 4 (source/acts/039.pdf, pages 2 and 3): the 2008 print runs the closing words of clause (1)
    # into sub-clause (b) and has small slips ("a person, who holds", "election Petition")
    (39, '329A'): [
        (0, '(1) Subject to the provisions of Chapter II of Part V [except sub-clause (e) of clause (1) of article 102], no election—'),
        (1, '(a) to either House of Parliament of a person who holds the office of Prime Minister at the time of such election or is appointed as Prime Minister after such election;'),
        (1, '(b) to the House of the People of a person who holds the office of Speaker of that House at the time of such election or who is chosen as the Speaker for that House after such election;'),
        (0, 'shall be called in question, except before such authority [not being any such authority as is referred to in clause (b) of article 329] or body and in such manner as may be provided for by or under any law made by Parliament and any such law may provide for all other matters relating to doubts and disputes in relation to such election including the grounds on which such election may be questioned.'),
        (0, '(2) The validity of any such law as is referred to in clause (1) and the decision of any authority or body under such law shall not be called in question in any court.'),
        (0, '(3) Where any person is appointed as Prime Minister or, as the case may be, chosen to the office of the Speaker of the House of the People, while an election petition referred to in clause (b) of article 329 in respect of his election to either House of Parliament or, as the case may be, to the House of the People is pending, such election petition shall abate upon such person being appointed as Prime Minister or, as the case may be, being chosen to the office of the Speaker of the House of the People, but such election may be called in question under any such law as is referred to in clause (1).'),
        (0, '(4) No law made by Parliament before the commencement of the Constitution (Thirty-ninth Amendment) Act, 1975, in so far as it relates to election petitions and matters connected therewith, shall apply or shall be deemed ever to have applied to or in relation to the election of any such person as is referred to in clause (1) to either House of Parliament and such election shall not be deemed to be void or ever to have become void on any ground on which such election could be declared to be void or has, before such commencement, been declared to be void under any such law and notwithstanding any order made by any court, before such commencement, declaring such election to be void, such election shall continue to be valid in all respects and any such order and any finding on which such order is based shall be and shall be deemed always to have been void and of no effect.'),
        (0, '(5) Any appeal or cross appeal against any such order of any court as is referred to in clause (4) pending immediately before the commencement of the Constitution (Thirty-ninth Amendment) Act, 1975, before the Supreme Court shall be disposed of in conformity with the provisions of clause (4).'),
        (0, '(6) The provisions of this article shall have effect notwithstanding anything contained in this Constitution.'),
    ],
    # the 42nd Amendment, s. 5 (source/acts/042.pdf): the closing words of clause (1) are their own paragraph
    (42, '31D'): [
        (0, '(1) Notwithstanding anything contained in article 13, no law providing for—'),
        (1, '(a) the prevention or prohibition of anti-national activities; or'),
        (1, '(b) the prevention of formation of, or the prohibition of, anti-national associations,'),
        (0, 'shall be deemed to be void on the ground that it is inconsistent with, or takes away or abridges any of the rights conferred by, article 14, article 19 or article 31.'),
        (0, '(2) Notwithstanding anything in this Constitution, Parliament shall have, and the Legislature of a State shall not have, power to make laws with respect to any of the matters referred to in sub-clause (a) or sub-clause (b) of clause (1).'),
        (0, '(3) Any law with respect to any matter referred to in sub-clause (a) or sub-clause (b) of clause (1) which is in force immediately before the commencement of section 5 of the Constitution (Forty-second Amendment) Act, 1976, shall continue in force until altered or repealed or amended by Parliament.'),
        (0, '(4) In this article,—'),
        (1, '(a) “association” means an association of persons;'),
        (1, '(b) “anti-national activity”, in relation to an individual or association, means any action taken by such individual or association—'),
        (2, '(i) which is intended, or which supports any claim, to bring about, on any ground whatsoever, the cession of a part of the territory of India or the secession of a part of the territory of India or which incites any individual or association to bring about such cession or secession;'),
        (2, '(ii) which disclaims, questions, threatens, disrupts or is intended to threaten or disrupt the sovereignty and integrity of India or the security of the State or the unity of the nation;'),
        (2, '(iii) which is intended, or which is part of a scheme which is intended, to overthrow by force the Government as by law established;'),
        (2, '(iv) which is intended, or which is part of a scheme which is intended, to create internal disturbance or the disruption of public services;'),
        (2, '(v) which is intended, or which is part of a scheme which is intended, to threaten or disrupt harmony between different religious, racial, language or regional groups or castes or communities;'),
        (1, '(c) “anti-national association” means an association—'),
        (2, '(i) which has for its object any anti-national activity;'),
        (2, '(ii) which encourages or aids persons to undertake or engage in any anti-national activity;'),
        (2, '(iii) the members whereof undertake or engage in any anti-national activity.'),
    ],
    # the 59th Amendment, s. 3(1) (source/acts/059.pdf, pages 1 and 2): the 2008 print misnumbers its items and runs
    # on into s. 3(2), which is not part of the article
    (59, '359A'): [
        (0, 'Notwithstanding anything in this Constitution, this Part shall, in relation to the State of Punjab, be subject to the following modifications, namely:—'),
        (1, '(a) in article 352,—'), (2, '(i) in clause (1),—'),
        (3, '(A) for the opening portion, the following shall be substituted, namely:—'),
        (3, '“If the President is satisfied that a grave emergency exists whereby—'),
        (4, '(a) the security of India or of any part of the territory thereof is threatened, whether by war or external aggression or armed rebellion; or'),
        (4, '(b) the integrity of India is threatened by internal disturbance in the whole or any part of the territory of Punjab,'),
        (3, 'he may, by Proclamation, make a declaration to that effect in respect of the whole of Punjab or of such part of the territory thereof as may be specified in the Proclamation.”;'),
        (3, '(B) in the Explanation,—'),
        (4, '(1) after the words “armed rebellion”, the words “, or that the integrity of India is threatened by internal disturbance in the whole or any part of the territory of Punjab,” shall be inserted;'),
        (4, '(2) after the words “or rebellion”, the words “or disturbance” shall be inserted;'),
        (2, '(ii) in clause (9), after the words “armed rebellion”, at both the places where they occur, the words “or internal disturbance” shall be inserted;'),
        (1, '(b) in article 358, in clause (1), after the words “or by external aggression”, the words “or by armed rebellion, or that the integrity of India is threatened by internal disturbance in the whole or any part of the territory of Punjab,” shall be inserted;'),
        (1, '(c) in article 359, for the words and figures “articles 20 and 21”, at both the places where they occur, the word and figures “article 20” shall be substituted.')],
    # the 88th Amendment, s. 2 (source/acts/088.pdf, page 2): the closing words apply to both (a) and (b)
    (88, '268A'): [
        (0, '(1) Taxes on services shall be levied by the Government of India and such tax shall be collected and appropriated by the Government of India and the States in the manner provided in clause (2).'),
        (0, '(2) The proceeds in any financial year of any such tax levied in accordance with the provisions of clause (1) shall be—'),
        (1, '(a) collected by the Government of India and the States;'),
        (1, '(b) appropriated by the Government of India and the States,'),
        (0, 'in accordance with such principles of collection and appropriation as may be formulated by Parliament by law.')],
}
# Changes to a rebuilt version's punctuation or capitals that an Act's own words require, where the edition's print
# carried into it: (article, version start, words as rebuilt, words as the Act gives them, source)
VERSION_FIX = [
    ('217', '1977-01-03', 'in succession.', 'in succession;', '42nd Amendment, s. 36(a): "or" inserted at the end of sub-clause (b)'),
    ('80', '1975-03-01', 'The Council of States', 'the Council of States', '35th Amendment, s. 3: "...Tenth Schedule, the Council of States"'),
    # words the 7th and 19th Amendments omitted, as the 1949 Gazette prints them: the official note quotes them without
    # the commas around them (or, for 368, as "Part A and Part B"; the Gazette, page 188, has "Parts A and B")
    ('368', '1950-01-26', 'specified in Part A and Part B of the First Schedule', 'specified in Parts A and B of the First Schedule', 'Gazette of 26 November 1949, page 188'),
    ('317', '1950-01-26', 'or Rajpramukh', 'or Rajpramukh,', 'Gazette of 26 November 1949, page 153'),
    ('356', '1950-01-26', 'or Rajpramukh, as the case may be', 'or Rajpramukh, as the case may be,', 'Gazette of 26 November 1949, page 175'),
    ('324', '1950-01-26', 'including the appointment of election tribunals', ', including the appointment of election tribunals', 'Gazette of 26 November 1949, page 159'),
    ('324', '1956-11-01', 'including the appointment of election tribunals', ', including the appointment of election tribunals', 'Gazette of 26 November 1949, page 159'),
    # the 4th Amendment, s. 3(b)(i), put the janmam words "after the word 'grant'", before the semicolon then ending (a)
    ('31A', '1955-04-27', 'similar grant; and in the States of', 'similar grant and in the States of', 'acts/004.pdf, page 2'),
    ('31A', '1956-11-01', 'similar grant; and in the States of', 'similar grant and in the States of', 'acts/004.pdf, page 2'),
    # the 30th Amendment prints "certifies—"; the edition's note quotes "certifies.—"
    ('133', '1973-02-27', 'the High Court certifies.—', 'the High Court certifies—', 'acts/030.pdf, page 1'),
    # the spot-check of 29 November 2026: punctuation and capitals the Acts print, which the official notes quote without
    ('31', '1972-04-20', 'shall affect any such law as is referred to in clause (2)', 'shall affect any such law as is referred to in clause (2).', 'acts/025.pdf, Gazette page 80'),
    ('31C', '1972-04-20', 'or article 31', 'or article 31;', 'acts/025.pdf, page 2, s. 3'),
    ('31C', '1977-01-03', 'or article 31', 'or article 31;', 'acts/025.pdf, page 2, s. 3'),
    ('145', '1977-02-01', 'The minimum number of Judges who are to sit for the purpose of deciding', 'the minimum number of Judges who are to sit for the purpose of deciding', 'acts/042.pdf, page 8, s. 26(c)'),
]
NOT_IN_FORCE = {'268A': (88, '2004-01-15')}
LEAVE_OUT = {}   # (370 was left out until 30 November 2026: it is now shown with a note on the 2019 orders)
def versions(n):
    CUR_ART[0] = n
    if n in LEAVE_OUT: return None, LEAVE_OUT[n]
    if n in NOT_IN_FORCE:
        act, frm = NOT_IN_FORCE[n]
        om = [r for r in T[n].get('fa', []) if r[1] == 'omit']
        base = act_article_text(act, n)
        if len(om) != 1 or not base: return None, 'never in force, and its text or removal cannot be found'
        paras_ = [list(p_) if isinstance(p_, tuple) else [[t_ for t_ in para_tokens([p_], 'act') if t_.k == 'P'][0].t, p_] for p_ in base]
        return [{'from': om[0][3], 'to': None, 'acts': [om[0][0]], 'p': [], 'why': None},
                {'from': frm, 'to': day_before(om[0][3]), 'acts': [act], 'p': [[l_, [[t_, 0]]] for l_, t_ in paras_], 'why': None, 'nf': 1}], None
    res, err = rebuild(n)
    if err: return None, err
    states, floating, deferred = res
    oldest = states[-1][1]
    added = not any(t.k == 'w' or t.k == '?' for t in oldest)
    if added:
        # added after 1950: the text as first inserted must match the inserting Act's own words
        ins = [s_ for s_ in states if s_[0] is not None and not any(t.k in 'w?' for t in s_[1])][-1]
        first = states[states.index(ins) - 1][1]
        act = ins[0]['row'][0]
        if not isinstance(act, int): raise ValueError(f'added by {act}, whose text we do not hold')
        single = states.index(ins) == 1     # never changed after it was added: its only version is today's text
        base = act_article_text(act, n)
        title = TITLES.get(n, '')
        if base and title and isinstance(base[0], str) and norm(base[0])[:len(norm(title))] == norm(title):
            base[0] = ' '.join(base[0].split()[len(title.split()):]).lstrip('.—- ')   # the heading, printed inline
        if not base:
            ps = [p_ for p_ in act_passages(act, n)]
            whole = [p_ for p_ in ps if not re.match(r'^(Provided|Explanation)', p_)]
            base = split_paras(whole[0]) if len(whole) == 1 else None
        states = states[:states.index(ins)]
        start, start_acts = ins[0]['date'], [ins[0]['row'][0]]          # it begins when its Act added it
        if single:
            fills, prefer, restore, printing = {}, {}, [], []
        elif base:
            CUR_ACT[0] = act
            fills, prefer, restore, printing = check(n, first, floating, base)   # line up with the Act's own text
            CUR_ACT[0] = None
        else:
            if any(t.k == '?' for t in first): raise ValueError(f'the wording the {act} Amendment inserted is not recorded, and its text is not in the compilation')
            rate = act_match(act, first)
            if rate < 0.97: raise ValueError(f'the wording as first inserted matches the {act} Amendment Act only {rate:.0%}')
            fills, prefer, restore, printing = {}, {}, [], []
    else:
        start, start_acts = START, []
        fills, prefer, restore, printing = check(n, oldest, floating)
    fills = {**ACTFILL, **fills}      # pieces recovered from the Acts' own words while undoing their changes
    today_ids = {id(t) for t in states[0][1]}
    # states[0] is today's text; states[i] (i >= 1) is the text just before change states[i][0] (newest first).
    # Changes on the same date make one version: keep the state before all of them.
    def acts_on(i, d):
        out = []
        while i < len(states) and states[i][0]['date'] == d:
            a_ = states[i][0]['row'][0]   # a step two Acts made the same day names both ("... Act, 1986 and ... Act, 1986")
            if not states[i][0].get('pendins'):          # an Act whose words never came into force made no version
                out += re.split(r'(?<=, \d{4}) and ', a_) if isinstance(a_, str) else [a_]
            i += 1
        return list(dict.fromkeys(out))
    first = states[1][0]['date'] if len(states) > 1 else start
    groups = [(first, None, states[0][1], states[0][2], None, acts_on(1, first) if len(states) > 1 else start_acts)]
    i = 1
    while i < len(states):
        d = states[i][0]['date']; j = i
        while j + 1 < len(states) and states[j + 1][0]['date'] == d: j += 1
        frm = states[j + 1][0]['date'] if j + 1 < len(states) else start
        groups.append((frm, day_before(d), states[j][1], states[j][2], states[j][0], acts_on(j + 1, frm) if j + 1 < len(states) else start_acts))
        i = j + 1
    out = []
    today_words = [t.t for t in states[0][1] if t.k == 'w']
    for frm, to, toks, unavail, e, acts in groups:
        WHY.clear()
        res = None if unavail else render(toks, frm, e, fills, prefer, restore, deferred)
        out.append({'from': frm, 'to': to, 'acts': acts, 'p': paras_of(res, today_words, today_ids) if res is not None else None, 'why': None if res is not None else (WHY[-1] if WHY else 'a change whose wording no note or Act records')})
    for v in out[1:]:
        if v['p']: v['p'] = tidy(v['p'], out[0]['p']); version_fix(n, v)
    # a change dated before the article itself came into force (the 70th Amendment changed article 239AA on 21 December
    # 1991; the 69th brought it into force on 1 February 1992) is part of the text from its first day
    k = len(out) - 1
    while k > 0:
        older, newer = out[k], out[k - 1]
        if older['from'] > newer['from']:
            newer['from'] = older['from']
            if added: newer['acts'] = older['acts'] + [a for a in newer['acts'] if a not in older['acts']]
            else: newer['pre'], newer['acts'] = newer['acts'], older['acts']   # 168: C.O. 3, the day before 26 January 1950
            del out[k]
        k -= 1
    for newer, older in zip(out, out[1:]):
        assert older['to'] == day_before(newer['from']) and older['from'] <= older['to'], ('versions out of order', n, older['from'], older['to'], newer['from'])
    return out, None


def _ptext(p):
    return ' '.join(r[0] for r in p[1] if r[1] != 2)


def _end_rule(ps, i):
    """how a paragraph should end once the words around it have changed: (marks to take off, mark to put on), or None.
    A colon or semicolon left with no proviso or item after it, or a sentence whose closing words (and full stop) a
    later Act added, ends with a full stop; a paragraph a proviso follows ends with a colon; and a list ends its
    entries the way the edition does: a semicolon between entries, a full stop (or a colon before a proviso) after the
    last. An Act that added an entry printed it with the full stop of a last entry, and no Act records the change."""
    l, s, nx = ps[i][0], _ptext(ps[i]), ps[i + 1] if i + 1 < len(ps) else None
    nt = _ptext(nx) if nx else ''
    # a list of phrases or names ("(b) the Laccadive, Minicoy and Amindivi Islands", "(c) Dadra and Nagar Haveli"), not
    # one whose entries are sentences ("(b) For the purpose of sub-clause (a), ..." in article 81, 1950)
    m_ = re.match(r'\(\w{1,4}\)\s*(\S+)', s)
    item = l >= 1 and m_ and (m_.group(1)[:1].islower() or len(s.split()) <= 7)
    if item and nx and nx[0] == l and re.match(r'\(\w{1,4}\)', nt) and s.endswith('.') and not s.endswith('..'): return ('.', ';')
    if item and nx and nx[0] == l and re.match(r'\(\w{1,4}\)', nt) and re.search(r'\w$', s) and (s.split() or [''])[-1].lower() not in FUNCTION: return ('', ';')   # an entry left bare where a later entry was added (269, 1983)
    if item and re.search(r'[^;]; ?$|^[^;]*;$', s) and not re.search(r'; (and|or)$', s) and not (nx and nx[0] == l and re.match(r'\(\w{1,4}\)', nt)):
        if nx and re.match(r'Provided', nt): return (';', ':')
        if nx is None or (nx[0] == 0 and re.match(r'\(\d+[A-Z]?\)', nt)): return (';', '.')   # the clause ends; not a definition list going on
    last = (s.split() or [''])[-1].lower()
    if nx and re.match(r'Provided', nt) and nx[0] <= l and re.search(r'\w$', s) and last not in FUNCTION: return ('', ':')
    if nx and re.match(r'Provided', nt) and nx[0] <= l and s.endswith('.') and not s.endswith('..'): return ('.', ':')   # a proviso brought back (216, 1950)
    open_ = nx is None or (nx[0] <= l and not re.match(r'(Provided|Explanation)', nt, re.I))
    if not open_: return None
    if nx is None and re.search(r'(?:;|; and|; or|,|:)$', s): return (re.search(r'(?:;|; and|; or|,|:)$', s).group(), '.')
    if s.endswith(':'): return (':', '.')
    # a sentence cut short where a later Act's closing words were undone ("make a declaration to that effect")
    if re.search(r'\w$', s) and last not in FUNCTION and (nx is None or re.match(r'\(\d+[A-Z]?\)', nt)): return ('', '.')
    return None


FUNCTION = set('and or nor but to of the a an by with for in on at as from under into upon than that which who whose any such this these those its his her their be being been is are was were shall may'.split())


def tidy(ps, today):
    """brackets and ends of paragraphs in an earlier version. The official text brackets words an Act inserted; a
    bracket opened in an earlier paragraph (or the heading) can close at the end of a paragraph the version keeps.
    The official text's own brackets ("[whether before or after ...]") always pair up within a paragraph."""
    out = []
    for l, runs in ps:
        depth, rs = 0, []
        for t, ch in runs:
            if ch == 2: rs.append([t, ch]); continue     # words added later: today's own, left as they are
            keep = []
            for c in t:
                if c == '[': depth += 1
                elif c == ']':
                    if depth == 0: continue
                    depth -= 1
                keep.append(c)
            x = re.sub(r'\s+(?=[.,;:])|\s+$', '', ''.join(keep)).strip()
            x = re.sub(r'(”?)\.\.(?!\.)', r'\1.', x)      # a full stop from the restored words and one from today's
            x = re.sub(r',{2,}', ',', x)
            # "the States of, Bihar": a name taken out from in front of its comma (168); "of, or" and "and, until" stay
            x = re.sub(r'\bStates of\s*,(?=\s+[A-Z])', 'States of', x)
            rs.append([x, ch])
        if depth:   # an unclosed "[" opens words a later Act added
            for r in rs: r[0] = r[0].replace('[', '')
        # across a caret (words added later sit between): "Constitution.‸." and "States of‸, Bihar" read as one
        words_ = [r for r in rs if r[1] != 2]
        for r0, r1 in zip(words_, words_[1:]):
            if r1[0][:1] in '.,;:' and (r0[0].endswith(r1[0][:1]) or r0[0].endswith('States of') and r1[0][:1] == ','):
                r1[0] = r1[0][1:].lstrip()
        out.append([l, [r for r in rs if r[0]]])
    out = [p for p in out if p[1]]
    for p in out:   # a note quotes a proviso's opening in lower case ("for “provided further that”", article 124)
        p[1][0][0] = re.sub(r'^(provided|explanation)\b', lambda m: m.group(1).capitalize(), p[1][0][0])
    same = {_ptext(today[i]) for i in range(len(today)) if _end_rule(today, i) is not None}   # how today's text ends its own
    for i in range(len(out)):
        e = _end_rule(out, i)
        if e is None or _ptext(out[i]) in same: continue
        cut, put = e
        k_ = max(j for j, r in enumerate(out[i][1]) if r[1] != 2); last = out[i][1][k_]
        last[0] = last[0][:len(last[0]) - len(cut)].rstrip() if cut else last[0]
        if not last[0]: out[i][1].pop(k_)
        if not _ptext(out[i]).endswith(put): out[i][1].append([put, 1])
    return out


def version_fix(n, v):
    """apply VERSION_FIX to a version: each correction must find its words exactly once, in one run. The text as
    adopted of an article transcribed by hand from the 1949 Gazette (370) takes the Gazette's levels, paragraph by
    paragraph, when its paragraphs line up with them"""
    h = E1950.get(n)
    if v['from'] == '1950-01-26' and v['p'] and h and all(isinstance(p, list) for p in h) and len(h) == len(v['p']):
        for p, (lvl, _) in zip(v['p'], h): p[0] = lvl
    # a numbered clause starts with a capital, whatever case a note quotes its first words in (81, 1956: "subject to the
    # provisions of art. 331"; the 7th Amendment, s. 4, prints "Subject")
    for p in v['p']:
        r = p[1][0] if p[0] == 0 and p[1] else None
        if r and r[1] != 2: r[0] = re.sub(r'^(\(\d+[A-Z]?\) )([a-z])', lambda m: m.group(1) + m.group(2).upper(), r[0])
    for art, frm, old, new, _ in VERSION_FIX:
        if art != n or frm != v['from'] or not v['p']: continue
        hits = [r for p in v['p'] for r in p[1] if r[1] != 2 and old in r[0]]
        assert len(hits) == 1 and hits[0][0].count(old) == 1, ('VERSION_FIX', n, frm, old)
        hits[0][0] = hits[0][0].replace(old, new)


def transition_check(data):
    """for each step from one version to the next, the words that appear must be found, in order, in the text of the
    Act or Acts credited with that step (Acts by other names, such as State reorganisation Acts, are not held)"""
    ok, bad, skipped = 0, [], 0
    for n, vs in data.items():
        for newer, older in zip(vs, vs[1:]):
            if not newer['p'] or not older['p']: continue
            acts = [a for a in newer['acts'] if isinstance(a, int)]
            if not acts or len(acts) != len(newer['acts']): skipped += 1; continue
            nw = [x for p in newer['p'] for r in p[1] if r[1] != 2 for w in r[0].split() for x in norm(w)]
            ow = [x for p in older['p'] for r in p[1] if r[1] != 2 for w in r[0].split() for x in norm(w)]
            pool = [w for a in acts for w in (act_words(a) or [])]
            fails = []
            for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ow, nw, autojunk=False).get_opcodes():
                if op in ('insert', 'replace') and j2 > j1:
                    chunk = nw[j1:j2]
                    m = difflib.SequenceMatcher(None, chunk, pool, autojunk=False)
                    got = sum(b.size for b in m.get_matching_blocks())
                    if got < len(chunk) * 0.9: fails.append(' '.join(chunk[:12]))
            if fails:
                bad.append((n, newer['from'], newer['acts'], fails[:2]))
                older['p'] = None
                older['why'] = f"failed the check against the words of the {', '.join(nth_(a) for a in newer['acts'])} Amendment"
            else: ok += 1
    return ok, bad, skipped


def nth_(n):
    return str(n) + ('th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')) if isinstance(n, int) else str(n)


POOL = {}
def act_words(a):
    """the Act's words from both copies we hold (the compilation drops a line now and then; the Gazette scans have OCR
    slips), so a word counts as the Act's if either copy has it"""
    if a not in POOL:
        out = []
        for f in (f'source/acts/text_ls/{a:03d}.txt', f'source/acts/text/{a:03d}.txt'):
            if os.path.exists(f):
                raw = re.sub(r'(\w)-\s*\n\s*(\w)', r'\1\2', open(f).read())
                out += [x for w in raw.split() for x in norm(w)] + ['|']
        POOL[a] = out or None
    return POOL[a]




def _clean_para(s):
    s = re.sub(r'\{\d+\}', '', s).replace('[', '').replace(']', '')
    s = re.sub(r'(\s*\*){3,}', '', s)
    return re.sub(r'\s+([,.;:])', r'\1', re.sub(r'\s+', ' ', s)).strip()


def post_front(n, vs):
    """the text in force (after the official edition) becomes today's version; the edition's text becomes the version
    before it, and every earlier version's marks are moved onto the new text: a word the engine marked as unchanged
    stays unmarked only if the new text keeps it, and words the new text adds show as '+'"""
    x = POST[n]; act = x['pe']['act']; wef = x['pe']['wef']
    post_p = [[lvl, [[_clean_para(s_), 0]]] for lvl, s_ in x['p']]
    key = lambda w: ' '.join(norm(w))
    ed = [w for p_ in vs[0]['p'] for r in p_[1] if r[1] != 2 for w in r[0].split() if key(w)]
    po = [w for p_ in post_p for r in p_[1] for w in r[0].split() if key(w)]
    edk, pok = [key(w) for w in ed], [key(w) for w in po]
    ops = difflib.SequenceMatcher(None, edk, pok, autojunk=False).get_opcodes()
    # one or two words that happen to match inside a replaced phrase ("year" in "after the year 2026" and "until the
    # year 2051") belong to the change: fold them in, so the phrase reads as one change
    merged = []
    for k, o in enumerate(ops):
        if o[0] == 'equal' and o[2] - o[1] <= 2 and 0 < k < len(ops) - 1 and ops[k - 1][0] != 'equal' and ops[k + 1][0] != 'equal':
            o = ('replace',) + o[1:]
        if merged and merged[-1][0] != 'equal' and o[0] != 'equal':
            p_ = merged[-1]; merged[-1] = ('replace', p_[1], o[2], p_[3], o[4])
        else: merged.append(o)
    ops = [('delete' if o[0] == 'replace' and o[3] == o[4] else 'insert' if o[0] == 'replace' and o[1] == o[2] else o[0],) + tuple(o[1:]) for o in merged]
    keep = [False] * len(ed)
    for op, i1, i2, j1, j2 in ops:
        if op == 'equal': keep[i1:i2] = [True] * (i2 - i1)
    def remark(vp):
        done = set(); out = []; e = 0
        def added(a, b, inclusive_start):
            got = []
            for k, (op, i1, i2, j1, j2) in enumerate(ops):
                if k in done or op == 'equal': continue
                if op == 'insert' and (a <= i1 < b or (inclusive_start and i1 == a)): got += po[j1:j2]; done.add(k)
                elif op == 'replace' and i1 < b and i2 > a and b > a: got += po[j1:j2]; done.add(k)
            return got
        for lvl, runs in vp:
            nr = []
            for text, kind in runs:
                ws = text.split()
                if kind == 1: nr.append([text, 1]); continue
                if kind == 2:
                    ws = [w for w in ws if key(w)]; wk = [key(w) for w in ws]
                    if wk != edk[e:e + len(ws)]:
                        nx = next((i for i in range(e, min(e + 80, len(ed))) if edk[i:i + len(ws)] == wk), None)
                        if nx is not None: e = nx
                    assert wk == edk[e:e + len(ws)], ('post_front: added words do not line up', n, text[:40])
                    pw = [po[j1 + (i - i1)] for op, i1, i2, j1, j2 in ops if op == 'equal' for i in range(max(e, i1), min(e + len(ws), i2))]
                    pw = added(e, e + len(ws), True) if not pw else pw
                    e += len(ws)
                    if pw: nr.append([' '.join(pw), 2])
                    continue
                for w in ws:
                    if not key(w):      # a lone mark of punctuation the engine split off: it keeps the mark of the word before
                        nr.append([w, nr[-1][1] if nr and nr[-1][1] != 2 else 0]); continue
                    if e >= len(ed) or key(w) != edk[e]:
                        # a word the engine shows as replaced stands for today's words, which it leaves out: skip them
                        nx = next((i for i in range(e, min(e + 80, len(ed))) if edk[i] == key(w)), None)
                        if nx is not None: e = nx
                    ins = added(e, e, True) if any(op == 'insert' and i1 == e for op, i1, i2, j1, j2 in ops) else []
                    if ins: nr.append([' '.join(ins), 2])
                    assert e < len(ed) and key(w) == edk[e], ('post_front: words do not line up', n, w, ed[e] if e < len(ed) else None)
                    nr.append([w, 0 if keep[e] else 1]); e += 1
            m = []
            for r in nr:
                if m and m[-1][1] == r[1]: m[-1][0] += ' ' + r[0]
                else: m.append(list(r))
            out.append([lvl, m])
        tail = added(len(ed), len(ed), True)
        if tail and out: out[-1][1].append([' '.join(tail), 2])
        return out
    front = {'from': wef, 'to': None, 'acts': [act], 'p': post_p, 'why': None}
    v0 = dict(vs[0], to=day_before(wef), p=remark(vs[0]['p']))
    rest = [dict(v, p=remark(v['p']) if v['p'] else None) for v in vs[1:]]
    return [front, v0] + rest


def fingerprint(x):
    """what an article's versions are built from: its text, notes and steps (make_data.py checks it is unchanged)"""
    return hashlib.sha1(json.dumps([x.get(k) for k in ('p', 'f', 'fh', 'fa', 'h', 'st')], ensure_ascii=False).encode()).hexdigest()[:12]


# A clause the edition shows only as an omission mark on its own line ("(4)* * * *" in 239B, "* * *" after 366(26)): every
# version from the omission on shows the mark too, where today's text has it (marks inside brackets, "[(4A)* * * *]",
# already come through as words)
def omission_marks(n, vs):
    P = T[n]['p']
    clean = lambda s: re.sub(r'\s+', ' ', re.sub(r'\{\d+\}|\[|\]', '', s)).strip()
    rtext = lambda runs: ' '.join(t for t, c in runs if c != 2)
    for i, (lvl, s) in enumerate(P):
        m = re.fullmatch(r'\{(\d+)\}\s*(\([0-9A-Za-z]+\))?\s*((?:\*\s*){3,})', s.strip())
        if not m or i == 0: continue
        k = int(m.group(1)); fh = T[n].get('fh') or []
        rows = fh[k - 1] if k - 1 < len(fh) else []
        rows = rows if rows and isinstance(rows[0], list) else [rows]
        om = [r for r in rows if len(r) > 3 and r[1] == 'omit' and r[3]]
        if not om: continue
        when = om[-1][3]; mark = (m.group(2) or '') + m.group(3).strip().replace(' ', ' ')
        prev = clean(P[i - 1][1])
        for v in vs[1:]:
            if not v['p'] or v['from'] < when: continue
            if any(rtext(r).replace(' ', '') == mark.replace(' ', '') for l, r in v['p']): continue
            at = [j for j, (l, r) in enumerate(v['p']) if re.sub(r'\s+', '', rtext(r)) == re.sub(r'\s+', '', prev)]
            if len(at) == 1: v['p'].insert(at[0] + 1, [lvl, [[mark, 0]]])


if __name__ == '__main__':
    rep = collections.Counter(); why = collections.defaultdict(list); data = {}
    for n, x in T.items():
        if not (x.get('f') or x.get('fa') or x.get('st')): rep['never amended'] += 1; continue
        try:
            v, err = versions(n)
        except ValueError as ex:
            v, err = None, '1950 check: ' + str(ex)
        if err:
            key = 'not rebuilt'
            rep[key] += 1
            why[re.sub(r'note \d+', 'note N', err)[:90]].append(n)
            continue
        omission_marks(n, v)
        if n in POST: v = post_front(n, v)
        full = all(x['p'] for x in v)
        kind = '' if re.fullmatch(r'\d+', n) else ' (added after 1950)'
        rep[('every version rebuilt' if full else 'rebuilt, some periods not available') + kind] += 1
        data[n] = v
    ok, bad, skipped = transition_check(data)
    fp = {n: fingerprint(POST.get(n, T[n])) for n in data}
    json.dump({'_about': __doc__.strip().split('\n')[0], 'fp': fp, 'a': data}, open('data/versions.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print(dict(rep))
    print(f'step check against the Acts: {ok} pass, {len(bad)} fail (the version before each is withdrawn), {skipped} not checkable')
    for b in bad: print('   failed:', b)
    for k, v in sorted(why.items(), key=lambda z: -len(z[1])): print(f'  {len(v):3} {k} :: {v[:10]}')
