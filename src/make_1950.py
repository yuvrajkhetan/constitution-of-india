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
    # from the check of every 1950 passage the earlier versions show against the Gazette's page images, 29 November 2026
    ('191', 'Parliament. For the purposes of this article', 'Parliament. (2) For the purposes of this article', 87),
    ('222', 'as a Judge of the other High Court, be entitled', 'as a Judge of the other Court, be entitled', 103),
    ('269', 'shall Taxes be levied and collected by the Government of levied collected by Union assigned the India', 'shall be levied and collected by the Government of India', 128),   # side notes run into the text
    ('269', 'leviable in that year, and distributed among', 'leviable in that year, and shall be distributed among', 128),
    ('270', 'represent proceeds attributed to States', 'represent proceeds attributable to States', 129),
    ('276', 'the maximum rate, of which exceed two hundred', 'the maximum rate, of which exceeded two hundred', 132),
    ('379', 'Explanation.—For the purpose of this clause,', 'Explanation.—For the purposes of this clause,', 196),
    ('380', 'in accordance with the provisions contained in office.', 'in accordance with the provisions contained in Chapter I of Part V and has entered upon his office.', 197),
    ('383', 'in accordance with the provisions of office.', 'in accordance with the provisions of Chapter II of Part VI and has entered upon his office.', 199),
    ('31', '(a) the provisions of any existing law, other than a law to which the provisions of clause (6) apply, or', '(a) the provisions of any existing law other than a law to which the provisions of clause (6) apply, or', 18),
]
# A line the 2008 print runs into the paragraph above, printed in the Gazette as its own line at clause level
# (article, the words it starts with, Gazette PDF page)
PARA_SPLIT = [('240', 'or both with such constitution', 114),
              ('191', '(2) For the purposes of this article', 87),
              ('133', 'and, where the judgment, decree or final order appealed from affirms', 62),
              ('230', 'any State specified in the First Schedule other than', 106),
              ('278', 'and, when an agreement is so entered into', 134),
              ('379', '(b) the manner in which the representatives', 196)]


# Articles whose 2008 print runs paragraphs together or drops words, transcribed in full from the Gazette's page images
# (238: PDF pages 110 to 113, where the print also drops the last words, "his disadvantage after his appointment.";
# 370: pages 189 and 190), with each paragraph's level as printed: (level, text)
HAND_1949 = {
    '238': [
        (0, 'The provisions of Part VI shall apply in relation to the States specified in Part B of the First Schedule as they apply in relation to the States specified in Part A of that Schedule subject to the following modifications and omissions, namely:—'),
        (1, '(1) For the word “Governor” wherever it occurs in the said Part VI, except where it occurs for the second time in clause (b) of article 232, the word “Rajpramukh” shall be substituted.'),
        (1, '(2) In article 152, for the word and letter “Part A” the word and letter “Part B” shall be substituted.'),
        (1, '(3) Articles 155, 156 and 157 shall be omitted.'),
        (1, '(4) In article 158,—'),
        (2, '(i) in clause (1), for the words “be appointed” the word “becomes” shall be substituted;'),
        (2, '(ii) for clause (3), the following clause shall be substituted, namely:—'),
        (3, '“(3) The Rajpramukh shall, unless he has his own residence in the principal seat of Government of the State, be entitled without payment of rent to the use of an official residence and shall be also entitled to such allowances and privileges as the President may, by general or special order, determine.”;'),
        (2, '(iii) in clause (4), the words “emoluments and” shall be omitted.'),
        (1, '(5) In article 159, after the words “seniormost Judge of that Court available” the words “or in such other manner as may be prescribed in that behalf by the President” shall be inserted.'),
        (1, '(6) In article 164, for the proviso to clause (1) the following proviso shall be substituted, namely:—'),
        (2, '“Provided that in the State of Madhya Bharat there shall be a Minister in charge of tribal welfare who may in addition be in charge of the welfare of the Scheduled Castes and backward classes or any other work.”'),
        (1, '(7) In article 168, for clause (1) the following clause shall be substituted, namely:—'),
        (2, '“(1) For every State there shall be a Legislature which shall consist of the Rajpramukh and—'),
        (3, '(a) in the State of Mysore, two Houses;'),
        (3, '(b) in other States, one House.”'),
        (1, '(8) In article 186, for the words “as are specified in the Second Schedule” the words “as the Rajpramukh may determine” shall be substituted.'),
        (1, '(9) In article 195, for the words “as were immediately before the commencement of this Constitution applicable in the case of members of the Legislative Assembly of the corresponding Province” the words “as the Rajpramukh may determine” shall be substituted.'),
        (1, '(10) In clause (3) of article 202—'),
        (2, '(i) for sub-clause (a), the following sub-clause shall be substituted, namely:—'),
        (3, '“(a) the allowances of the Rajpramukh and other expenditure relating to his office as determined by the President by general or special order;”'),
        (2, '(ii) for sub-clause (f) the following sub-clauses shall be substituted, namely:—'),
        (3, '“(f) in the case of the State of Travancore-Cochin, a sum of fifty-one lakhs of rupees required to be paid annually to the Devaswom fund under the covenant entered into before the commencement of this Constitution by the Rulers of the Indian States of Travancore and Cochin for the formation of the United State of Travancore and Cochin;'),
        (3, '(g) any other expenditure declared by this Constitution, or by the Legislature of the State by law, to be so charged.”'),
        (1, '(11) In article 208, for clause (2), the following clause shall be substituted, namely:—'),
        (2, '“(2) Until rules are made under clause (1), the rules of procedure and standing orders in force immediately before the commencement of this Constitution with respect to the Legislature for the State or, where no House of the Legislature for the State existed, the rules of procedure and standing orders in force immediately before such commencement with respect to the Legislative Assembly of such Province as may be specified in that behalf by the Rajpramukh of the State, shall have effect in relation to the Legislature of the State subject to such modifications and adaptations as may be made therein by the Speaker of the Legislative Assembly or the Chairman of the Legislative Council, as the case may be.”'),
        (1, '(12) In clause (2) of article 214, for the word “Province” the words “Indian State” shall be substituted.'),
        (1, '(13) For article 221, the following article shall be substituted, namely:—'),
        (2, '221. (1) There shall be paid to the Judges of each High Court such salaries as may be determined by the President after consultation with the Rajpramukh.'),
        (2, '(2) Every Judge shall be entitled to such allowances and to such rights in respect of leave of absence and pension as may from time to time be determined by or under law made by Parliament and, until so determined, to such allowances and rights as may be determined by the President after consultation with the Rajpramukh:'),
        (2, 'Provided that neither the allowances of a Judge nor his rights in respect of leave of absence or pension shall be varied to his disadvantage after his appointment.”'),
    ],
    '370': [
        (0, '(1) Notwithstanding anything in this Constitution,—'),
        (1, '(a) the provisions of article 238 shall not apply in relation to the State of Jammu and Kashmir;'),
        (1, '(b) the power of Parliament to make laws for the said State shall be limited to—'),
        (2, '(i) those matters in the Union List and the Concurrent List which, in consultation with the Government of the State, are declared by the President to correspond to matters specified in the Instrument of Accession governing the accession of the State to the Dominion of India as the matters with respect to which the Dominion Legislature may make laws for that State; and'),
        (2, '(ii) such other matters in the said Lists as, with the concurrence of the Government of the State, the President may by order specify.'),
        (0, 'Explanation.—For the purposes of this article, the Government of the State means the person for the time being recognised by the President as the Maharaja of Jammu and Kashmir acting on the advice of the Council of Ministers for the time being in office under the Maharaja’s Proclamation dated the fifth day of March, 1948;'),
        (1, '(c) the provisions of article 1 and of this article shall apply in relation to that State;'),
        (1, '(d) such of the other provisions of this Constitution shall apply in relation to that State subject to such exceptions and modifications as the President may by order specify:'),
        (2, 'Provided that no such order which relates to the matters specified in the Instrument of Accession of the State referred to in paragraph (i) of sub-clause (b) shall be issued except in consultation with the Government of the State:'),
        (2, 'Provided further that no such order which relates to matters other than those referred to in the last preceding proviso shall be issued except with the concurrence of that Government.'),
        (0, '(2) If the concurrence of the Government of the State referred to in paragraph (ii) of sub-clause (b) of clause (1) or in the second proviso to sub-clause (d) of that clause be given before the Constituent Assembly for the purpose of framing the Constitution of the State is convened, it shall be placed before such Assembly for such decision as it may take thereon.'),
        (0, '(3) Notwithstanding anything in the foregoing provisions of this article, the President may, by public notification, declare that this article shall cease to be operative or shall be operative only with such exceptions and modifications and from such date as he may specify:'),
        (0, 'Provided that the recommendation of the Constituent Assembly of the State referred to in clause (2) shall be necessary before the President issues such a notification.'),
    ],
}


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
    for a, ps in HAND_1949.items(): arts[a] = [list(p) for p in ps]
    json.dump({'_about': __doc__.strip().split('\n')[0], 'pages': start, 'a': arts}, open('data/text1950.json', 'w'), ensure_ascii=False, indent=0)
    print(len(arts), 'articles; first', list(arts)[:3], 'last', list(arts)[-3:])
