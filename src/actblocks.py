"""The wording an Amendment Act put into an article, read from the Act itself.

For Acts 1 to 94 the text is the Lok Sabha compilation's digital text (source/acts/compilation_LS2008.pdf, side
headings removed by position, see make_1950.page_lines); for later Acts, the Gazette copy's own text layer
(source/acts/text/NNN.txt). blocks(act, art) returns the quoted passages in the sections that amend article art, each
as {'label': '(2)' or '71.' or '', 'text': ..., 'intro': the amending words before it}."""
import re, json, os, functools

LS_PAGES = {int(k): v for k, v in json.load(open(os.path.join(os.path.dirname(__file__), 'data/ls_act_pages.json'))).items()}


@functools.lru_cache(None)
def act_text(act):
    if act in LS_PAGES:
        import make_1950
        end = LS_PAGES.get(act + 1, LS_PAGES[act] + 40)
        lines = [t for p in range(LS_PAGES[act], end + 1) for _, t in make_1950.page_lines(p)]
        # the compilation runs the next Act on from the same page: stop at the next Act's title
        out, titles = [], 0
        for t in lines:
            if re.match(r'^THE CONSTITUTION \(', t):
                titles += 1
                if titles == 2: break
            out.append(t)
        text = '\n'.join(out)
        # the compilation's running heads, which can land mid-line
        return re.sub(r'\s*\b(?:CONSTITUTION AMENDMENT IN INDIA|AMENDMENT IN INDIA|CONSTITUTION AMENDMENT)\b\s*', ' ', text)
    f = f'source/acts/text/{act:03d}.txt'
    if not os.path.exists(f): return None
    out = []
    for line in open(f).read().split('\n'):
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
def vocab():
    T = json.load(open(os.path.join(os.path.dirname(__file__), 'site/text.json')))['a']
    return {w.lower().strip('.,;:()“”"') for x in T.values() for _, s in x.get('p', []) for w in re.sub(r'\{\d+\}|\[|\]|\*', ' ', s).split()}


def join(s):
    # a word split at a line end: rejoined if the whole is a real word ("not-/withstanding"), else the hyphen stays
    s = re.sub(r'(\w+)-[ \t]*\n\s*(\w+)', lambda m: (m.group(1) + m.group(2)) if (m.group(1) + m.group(2)).lower() in vocab() else (m.group(1) + '-' + m.group(2)), s)
    s = re.sub(r'(\w+)- (\w+)', lambda m: (m.group(1) + m.group(2)) if (m.group(1) + m.group(2)).lower() in vocab() else m.group(0), s)
    return re.sub(r'\s+', ' ', s).strip()


def blocks(act, art):
    t = act_text(act)
    if not t: return []
    out = _blocks(act, art, t)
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
    out = []
    for no, sec in sections(t):
        if not pat.search(join(sec)): continue
        s = join(sec)
        # quoted passages: from an opening quotation mark after "namely:—" / "substitute—" / "insert—" to its close
        for m in re.finditer(r'(?:namely\s*:?\s*[—-]+|substitute\s*[—-]+|insert\s*[—-]+|added\s*,?\s*namely\s*:?\s*[—-]+)\s*(?:new articles? [\dA-Z ]{1,8}\.\s*)?(\(\w+\)\s*)?[“"‘\']', s):
            rest = (m.group(1) or '') + s[m.end():]
            end = re.search(r'[”"’\'](?=\s*\.\s*[”"’\']|\s*[;.,]|\s+and\b|\s*$|\s+[A-Z]{2,}|\s+\d{1,2}\.\s|\s+\([a-z]{1,3}\)\s)', rest)
            body = rest[:end.start()] if end else rest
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
