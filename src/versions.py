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
import json, re, difflib, collections, datetime, os

T = json.load(open('site/text.json'))['a']
E1950 = json.load(open('data/text1950.json'))['a']
AMD = {a['n']: a for a in json.load(open('site/core.json'))['amd']}
START = '1950-01-26'


class Tok:
    __slots__ = ('k', 't', 'src')   # k: 'P' paragraph start (t = level), 'w' word, '?' unknown passage
    def __init__(s, k, t, src=None): s.k, s.t, s.src = k, t, src
    def __repr__(s): return f'{s.k}:{s.t}'


class Node:
    def __init__(s, k, kind, kids=None): s.k, s.kind, s.kids = k, kind, kids or []


TOK = re.compile(r'\{(\d+)\}\[|\{(\d+)\}\s*(?:\([0-9A-Za-z]+\)\s*)?(?:\*\s*){3,}|\{(\d+)\}|\]|[^\s\]{}]+')


def parse(paras):
    root = Node(None, 'root'); st = [root]; lit = collections.Counter()   # the edition's own square brackets
    for lvl, s in paras:
        st[-1].kids.append(Tok('P', lvl))
        for m in TOK.finditer(re.sub(r'<[^>]+>', '', s)):
            t = m.group(0)
            if m.group(1): n = Node(int(m.group(1)), 'br'); st[-1].kids.append(n); st.append(n)
            elif m.group(2): st[-1].kids.append(Node(int(m.group(2)), 'om'))
            elif m.group(3): pass
            elif t == ']' and lit[len(st)]:
                lit[len(st)] -= 1
                last = next((x for x in reversed(st[-1].kids) if isinstance(x, Tok) and x.k == 'w'), None)
                if last: last.t += ']'
                else: st[-1].kids.append(Tok('w', ']'))
            elif t == ']' and len(st) > 1: st.pop()
            else:
                lit[len(st)] += t.count('[') - t.count(']')
                st[-1].kids.append(Tok('w', t))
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
    out = []
    for p in (base if base is not None else E1950[n]):
        lab = re.match(r'\((\d+[A-Z]?|[a-z]{1,2}|[ivx]+)\)', p)
        lvl = 0 if not lab or re.fullmatch(r'\d+[A-Z]?', lab.group(1)) else (2 if re.fullmatch(r'[ivx]+', lab.group(1)) and lab.group(1) not in ('i', 'v', 'x') else 1)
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


def rebuild(n):
    x = T[n]; heads = set(x.get('h') or [])
    root = parse(x.get('p', []))
    if x.get('st') and not x.get('p'): root = Node(None, 'root')   # omitted article: nothing printed today
    if len(x.get('p', [])) == 1 and re.match(r'^Articles? [\dA-Z, ]+(and \d+ )?subs\.', x['p'][0][1]) and '(w.e.f.' in x['p'][0][1]:
        root = Node(None, 'root')                                    # only an editorial line: no wording today
    ev = events_of(x)
    # an article cannot change before it exists: a change deemed in force before the article was inserted (the 70th
    # Amendment's change to 239AA, deemed from 21 December 1991, before the 69th's 239AA took effect) comes after it
    ins = [e for e in ev if e['row'][1] in ('ins', 'add') and ((e['k'] in heads and e['step'] == 0 and e['k'] == 1) or (e['k'] is None and (not e['row'][8] or str(e['row'][8]).startswith('a new article'))))]
    first = min((e['date'] for e in ins), default=None)
    for e in ev: e['order'] = max(e['date'], first) if first and e not in ins else e['date']
    ev.sort(key=lambda e: (e['order'], e not in ins, e['step'], depth_of(root, e['k']) if e['k'] else 0), reverse=True)
    states = [(None, flat(root), False)]   # (event that ends this state, tokens, unavailable)
    holes = 0; floating = []; deferred = []
    for e in ev:
        a, v, o, d, r, inv, pend, fix, w, nw = e['row'][:10]
        if v in ('see', 'other', 'inv', 'pend', 'undo') or pend in (1, 2): continue
        if e['k'] is not None:
            hits = list(nodes(root, e['k']))
            note = x['f'][e['k'] - 1]
            whole_art = re.search(r'\bfor arts?[.,]|for articles?\b', note)
            if not hits and e['k'] in heads and not whole_art and (re.search(r'heading', note, re.I) or re.search(r'for ["“]', note)):
                continue                                              # only the heading changed; the text did not
            if not hits:
                if e['k'] in heads and v in ('subs',) and not w:      # the whole article replaced (filled from 1950, so
                                                                      # safe even if only the heading changed)
                    root = Node(e['k'], 'root', [Tok('P', 0), Tok('?', 'whole', e)])
                elif e['k'] in heads and v in ('ins', 'add'):
                    root = Node(None, 'root')
                elif e['k'] in heads and v == 'omit':
                    root = Node(e['k'], 'root', [Tok('P', 0), Tok('?', 'whole', e)])
                elif v in ('omit', 'subs', 'renum'):                  # unmarked: what it removed is unknown
                    holes += 1
                elif v in ('ins', 'add') and holes:
                    holes -= 1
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
            for parent, i in hits:
                if v in ('ins', 'add'): new = []
                elif v in ('subs', 'omit', 'renum'): new = words(o, e) if o else [Tok('?', 'gap', e)]
                else: return None, f"note {e['k']}: cannot undo a change of kind {v}"
                parent.kids[i] = Node(e['k'], 'br', new)
        else:
            seq = flat(root)
            if w in ('the heading', 'the marginal heading'): continue
            whole = not w or w.startswith('a new article') or w.startswith('the original article')
            if v in ('ins', 'add') and whole: root = Node(None, 'root')
            elif v in ('omit', 'subs') and whole and not o: root = Node(None, 'root', [Tok('P', 0), Tok('?', 'whole', e)])
            elif nw and any(t.k == '?' for t in seq) and not [i for i in range(len(seq)) if [t.t if t.k == 'w' else None for t in seq[i:i + len(nw.split())]] == nw.split()]:
                deferred.append(e)            # inside a passage later replaced wholesale: applied forward onto its 1950 words
            elif not nw and not (v == 'omit' and o) and any(t.k == '?' for t in seq):
                deferred.append(e)            # no words to apply: the versions it affects will be marked not available
            elif nw:
                tgt = nw.split()
                pos = [i for i in range(len(seq)) if [t.t if t.k == 'w' else None for t in seq[i:i + len(tgt)]] == tgt]
                if len(pos) != 1: return None, f"the {a} Amendment's new words \"{nw}\" are found {len(pos)} times"
                i = pos[0]
                rep = [] if v in ('ins', 'add') else (words(o, e) if o else [Tok('?', 'gap', e)])
                root = Node(None, 'root', seq[:i] + rep + seq[i + len(tgt):])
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
    kw = [w for w, t in K if w is not None]; kt = [t for w, t in K if w is not None]
    ph = {}; c = 0
    for w, t in K:
        if w is None: ph[t] = c
        else: c += 1
    ew = [w for w, _ in EW]
    fill, prefer, restore, printing = {}, {}, [], []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, kw, ew, autojunk=False).get_opcodes():
        if op == 'equal': continue
        here = [p for p, at in ph.items() if i1 <= at <= i2 and p not in fill]
        etoks = list(dict.fromkeys(t for _, t in EW[j1:j2]))
        if here:
            if len(here) > 1 and len({ph[p] for p in here}) == 1 and len({p.src['date'] if isinstance(p.src, dict) else None for p in here}) == 1:
                for p in here[1:]: fill[p] = (j1, j1)       # side by side and from the same change: one shared gap
                here = here[:1]
            if len(here) > 1: raise ValueError(f'two unknown passages meet near "{" ".join(ew[max(0, j1 - 4):j1 + 4])}"')
            if i2 - i1 > 3: raise ValueError(f'{i2 - i1} rebuilt words do not match near "{" ".join(kw[i1:i1 + 6])}"')
            fill[here[0]] = (j1, j2); continue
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
        if src == {True} and i2 - i1 == j2 - j1 and i2 - i1 <= 2 and all(difflib.SequenceMatcher(None, a, b).ratio() >= 0.75 for a, b in zip(kw[i1:i2], ew[j1:j2])):
            printing.append((' '.join(kw[i1:i2]), ' '.join(ew[j1:j2]))); continue   # a spelling variant: today's wording stays
        raise ValueError(f'differs from the 1950 text: "{" ".join(kw[max(0, i1 - 3):i2 + 3])}" against "{" ".join(ew[max(0, j1 - 3):j2 + 3])}"')
    for p in ph:
        if p not in fill: raise ValueError('an unknown passage lines up with nothing in the 1950 text')
    fills = {p: [t for t in ET[ET.index(EW[j1][1]):ET.index(EW[j2 - 1][1]) + 1]] if j2 > j1 else [] for p, (j1, j2) in fill.items()}
    return fills, prefer, restore, printing


def find_words(toks, target):
    """positions where the normalised words of target start, among the word tokens of toks"""
    tw = [(i, x) for i, t in enumerate(toks) if t.k == 'w' for x in norm(t.t)]
    g = [x for x in norm(target)]
    return [tw[i][0] for i in range(len(tw) - len(g) + 1) if [x for _, x in tw[i:i + len(g)]] == g and (i == 0 or tw[i - 1][0] != tw[i][0])], len(g), tw


def apply_forward(region, e):
    """apply one deferred change to a passage's 1950 words; returns the new tokens, or None if it cannot be placed"""
    a, v, o, d, r, inv, pend, fix, w, nw = e['row'][:10]
    if v in ('subs', 'omit', 'renum') and o:
        pos, ln, tw = find_words(region, o)
        if len(pos) != 1: return None
        i = pos[0]; idx = [j for j, _ in tw]; k = idx.index(i)
        end = idx[k + ln - 1]
        return region[:i] + (words(nw, e) if v != 'omit' else []) + region[end + 1:]
    m = re.search(r'after the words? [“"]([^”"]+)[”"]', w or '')
    if v in ('ins', 'add') and nw and m:
        pos, ln, tw = find_words(region, m.group(1))
        if len(pos) != 1: return None
        i = pos[0]; idx = [j for j, _ in tw]; end = idx[idx.index(i) + ln - 1]
        return region[:end + 1] + words(nw, e) + region[end + 1:]
    return None


WHY = []
def render(toks, frm, e_of_state, fills, prefer, restore, deferred):
    out = list(toks)
    for ev, a, b, et in restore:   # put back words a recorded omission removed, where the edition does not mark them
        if e_of_state is not None and e_of_state['date'] <= ev['date']:
            ia = out.index(a) if a in out else -1
            if a is None or (ia >= 0 and (b is None or (ia + 1 < len(out) and out[ia + 1] is b))):
                out[ia + 1:ia + 1] = et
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
        later = [t for t in phs if isinstance(t.src, dict) and t.src['date'] > e['date']]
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
        if t.k == '?': res += regions[t]
        elif t in prefer:
            if prefer[t]: res += prefer[t]
        else: res.append(t)
    return res


def paras_of(res, today_words, today_ids):
    vt = [t for t in res if t.k == 'w']; vw = [t.t for t in vt]
    diff = set()
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [' '.join(norm(w)) for w in vw], [' '.join(norm(w)) for w in today_words], autojunk=False).get_opcodes():
        if op != 'equal': diff.update(range(i1, i2))
    # a word is marked if it is not today's own word: words restored from a note or Act always, 1950 words where they differ
    changed = {i for i, t in enumerate(vt) if id(t) not in today_ids and (t.src != '1950' or i in diff)}
    paras, wi = [], 0
    for t in res:
        if t.k == 'P': paras.append([t.t, []]); continue
        if t.k != 'w': continue
        if not paras: paras.append([0, []])
        ch = 1 if wi in changed else 0; wi += 1
        runs = paras[-1][1]
        glue = re.fullmatch(r'[.,;:)\]’”]+', t.t) is not None
        if runs and (runs[-1][1] == ch or glue): runs[-1][0] += ('' if glue else ' ') + t.t
        else: runs.append([t.t, ch])
    return [p for p in paras if p[1]]


LS_PAGES = {int(k): v for k, v in json.load(open('data/ls_act_pages.json')).items()}
_LS_LINES = {}
VOCAB = {w.lower().strip('.,;:()“”"') for x in T.values() for _, s_ in x.get('p', []) for w in re.sub(r'\{\d+\}|\[|\]|\*', ' ', s_).split()}
def act_article_text(act, art):
    """the text of article art as the Act inserted it (Acts 1 to 94, from the Lok Sabha compilation's digital text),
    as paragraphs; None if it cannot be found cleanly"""
    if act not in LS_PAGES: return None
    import make_1950
    if act not in _LS_LINES:
        end = LS_PAGES.get(act + 1, LS_PAGES[act] + 40)
        _LS_LINES[act] = [t for p in range(LS_PAGES[act], end + 1) for _, t in make_1950.page_lines(p)
                          if not (t.isupper() and len(t) > 3) and not re.match(r'^(PART|CHAPTER)\b', t)]
    text = ''
    for t in _LS_LINES[act]:   # join lines; keep a line-end hyphen unless the joined word is a real word
        if text.endswith('-'):
            a_ = re.search(r'(\S+)-$', text).group(1); b_ = t.split(' ')[0]
            text = text[:-1] + ('' if (a_ + b_).lower().strip('.,;:') in VOCAB else '-') + t
        else: text = (text + '\n' + t) if text else t
    text = re.sub(r'\b(\d{2,3})[ -]([A-Z]{1,3})\.', r'\1\2.', text)         # "243 B." and "243-O." -> "243B.", "243O."
    num = art.replace('-', '')
    m = [x for x in re.finditer(r'(?:^|\n)[“"‘\']?' + re.escape(num) + r'\.\s', text)]
    if len(m) != 1: return None
    rest = text[m[0].end():]
    # it ends where the next article or section of the Act starts a line, or at its closing quotation mark
    end = re.search(r'\n[“"‘\']?\d{1,3}[A-Z]{0,3}\.\s|[.;:][”’"\']\.?[”’"\']?(?=\s|$)', rest)
    body = rest[:end.start() + (1 if end.group(0)[:1] in '.;:' else 0)] if end else rest
    body = body.replace('\n', ' ')
    body = re.sub(r'^[^.]{3,120}\.—\s*', '', body)                            # a heading printed inline ("Saving of laws ....—")
    paras = re.split(r' (?=\((?:\d+[A-Z]?|[a-z]{1,4})\) (?!of\b|or\b|and\b|to\b|shall\b|in\b))| (?=Provided (?:that|further))| (?=Explanation)', body.strip())
    return [x.strip() for x in paras if x.strip()] or None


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


LEAVE_OUT = {'370': 'changed in 2019 by Presidential orders declaring most of it inoperative, which a "text as it stood" view cannot show fairly'}
def versions(n):
    if n in LEAVE_OUT: return None, LEAVE_OUT[n]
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
        states = states[:states.index(ins)]
        if single:
            fills, prefer, restore, printing = {}, {}, [], []
        elif base:
            fills, prefer, restore, printing = check(n, first, floating, base)   # line up with the Act's own text
        else:
            if any(t.k == '?' for t in first): raise ValueError(f'the wording the {act} Amendment inserted is not recorded, and its text is not in the compilation')
            rate = act_match(act, first)
            if rate < 0.97: raise ValueError(f'the wording as first inserted matches the {act} Amendment Act only {rate:.0%}')
            fills, prefer, restore, printing = {}, {}, [], []
    else:
        fills, prefer, restore, printing = check(n, oldest, floating)
    today_ids = {id(t) for t in states[0][1]}
    # states[0] is today's text; states[i] (i >= 1) is the text just before change states[i][0] (newest first).
    # Changes on the same date make one version: keep the state before all of them.
    def acts_on(i, d):
        out = []
        while i < len(states) and states[i][0]['date'] == d: out.append(states[i][0]['row'][0]); i += 1
        return list(dict.fromkeys(out))
    first = states[1][0]['date'] if len(states) > 1 else START
    groups = [(first, None, states[0][1], states[0][2], None, acts_on(1, first))]
    i = 1
    while i < len(states):
        d = states[i][0]['date']; j = i
        while j + 1 < len(states) and states[j + 1][0]['date'] == d: j += 1
        frm = states[j + 1][0]['date'] if j + 1 < len(states) else START
        groups.append((frm, day_before(d), states[j][1], states[j][2], states[j][0], acts_on(j + 1, frm) if j + 1 < len(states) else []))
        i = j + 1
    out = []
    today_words = [t.t for t in states[0][1] if t.k == 'w']
    for frm, to, toks, unavail, e, acts in groups:
        WHY.clear()
        res = None if unavail else render(toks, frm, e, fills, prefer, restore, deferred)
        out.append({'from': frm, 'to': to, 'acts': acts, 'p': paras_of(res, today_words, today_ids) if res is not None else None, 'why': None if res is not None else (WHY[-1] if WHY else 'a change whose wording no note or Act records')})
    return out, None


def transition_check(data):
    """for each step from one version to the next, the words that appear must be found, in order, in the text of the
    Act or Acts credited with that step (Acts by other names, such as State reorganisation Acts, are not held)"""
    ok, bad, skipped = 0, [], 0
    for n, vs in data.items():
        for newer, older in zip(vs, vs[1:]):
            if not newer['p'] or not older['p']: continue
            acts = [a for a in newer['acts'] if isinstance(a, int)]
            if not acts or len(acts) != len(newer['acts']): skipped += 1; continue
            nw = [x for p in newer['p'] for r in p[1] for w in r[0].split() for x in norm(w)]
            ow = [x for p in older['p'] for r in p[1] for w in r[0].split() for x in norm(w)]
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
        full = all(x['p'] for x in v)
        kind = '' if re.fullmatch(r'\d+', n) else ' (added after 1950)'
        rep[('every version rebuilt' if full else 'rebuilt, some periods not available') + kind] += 1
        data[n] = v
    ok, bad, skipped = transition_check(data)
    json.dump({'_about': __doc__.strip().split('\n')[0], 'a': data}, open('data/versions.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print(dict(rep))
    print(f'step check against the Acts: {ok} pass, {len(bad)} fail (the version before each is withdrawn), {skipped} not checkable')
    for b in bad: print('   failed:', b)
    for k, v in sorted(why.items(), key=lambda z: -len(z[1])): print(f'  {len(v):3} {k} :: {v[:10]}')
