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
         ('“192. (1) if any question arises', '“192. (1) If any question arises', 'acts/042.pdf'),
         # the spot-check of 30 November 2026
         ('determination of such question is necessary', 'determination of such questions is necessary', 'acts/042.pdf, page 7 (131A(2)(b))'),
         ('invalid by the High Court unless —', 'invalid by the High Court unless—', 'acts/042.pdf, page 12 (228A)'),
         ('Explanation—In computing', 'Explanation.—In computing', 'acts/042.pdf, page 13 (228A)')],
    89: [('annually and such other times', 'annually and at such other times', 'acts/089.pdf, page 2')],
}

ACT_FIX_GAZ = {   # from the Gazette copies with a text layer, each difference checked on the page image, 29 November 2026
    4: [
        ('principles on which and the manner', 'principles on which, and the manner', 'acts/004.pdf, page 1'),
    ],
    6: [
        ('a State shall in so far as', 'a State shall, in so far as', 'acts/006.pdf, page 2'),
    ],
    7: [
        ('Subject to the Provisions of article 333', 'Subject to the provisions of article 333', 'acts/007.pdf, page 7'),
        ('not less than sixty members', 'not less than sixty, members', 'acts/007.pdf, page 7'),
        ('Explanation—In this clause', 'Explanation.—In this clause', 'acts/007.pdf, page 7'),
        ('to, or from any Union territory', 'to, or from, any Union territory', 'acts/007.pdf, page 16'),
        ('Omit Part IX Article 244—', 'Omit Part IX. Article 244.—', 'acts/007.pdf, page 16'),
        ('not specified in that Scheduled', 'not specified in that Schedule', 'acts/007.pdf, page 18'),
        ('(1) in article 81— (a)', '(1) In article 81,— (a)', 'acts/007.pdf, page 19'),
        ('any such High Court— (a)', 'any such High Court,— (a)', 'acts/007.pdf, page 9'),
        ('for subordinate courts, be construed', 'for subordinate courts be construed', 'acts/007.pdf, page 9'),
        ('subordinate courts are situated;', 'subordinate courts are situate;', 'acts/007.pdf, page 9'),
        ('executive power or the State extends”.', 'executive power of the State extends.”.', 'acts/007.pdf, page 10'),
        ('shall be charged on and paid out of, the Consolidated Fund of the State of Madras', 'shall be charged on, and paid out of, the Consolidated Fund of the State of Madras', 'acts/007.pdf, page 10'),
        ('the endeavour of State and of', 'the endeavour of every State and of', 'acts/007.pdf, page 11'),
        ('instruction in the mother tongue at', 'instruction in the mother-tongue at', 'acts/007.pdf, page 11'),
        ('proper functioning for the regional committees', 'proper functioning of the regional committees', 'acts/007.pdf, page 12'),
        ('Power of the President to adopt laws', 'Power of the President to adapt laws.', 'acts/007.pdf, page 12'),
        ('(Seventh Amendment) Act 1956,', '(Seventh Amendment) Act, 1956,', 'acts/007.pdf, page 12'),
        ('the President, may by order made', 'the President may by order made', 'acts/007.pdf, page 12'),
    ],
    13: [
        ('anything in this Constitution —', 'anything in this Constitution,—', 'acts/013.pdf, page 1'),
        ('(b) the Government of Nagaland shall have special responsibility', '(b) the Governor of Nagaland shall have special responsibility', 'acts/013.pdf, page 2'),
        ('individual judgement as to the action to be taken', 'individual judgment as to the action to be taken', 'acts/013.pdf, page 2'),
        ('individual judgement, the decisions of the Governor', 'individual judgment, the decision of the Governor', 'acts/013.pdf, page 2'),
        ('his individual judgement:', 'his individual judgment:', 'acts/013.pdf, page 2'),
        ('(ii) the qualification for being chosen', '(ii) the qualifications for being chosen', 'acts/013.pdf, page 3'),
        ('to be paid to members of the regional council;', 'to be paid to members of, the regional council;', 'acts/013.pdf, page 3'),
        ('their conditions of service; and', 'their conditions of services, and', 'acts/013.pdf, page 3'),
        ('by public notification specify in this behalf, (a)', 'by public notification specify in this behalf,— (a)', 'acts/013.pdf, page 3'),
        ('to the Government of Nagaland to meet the requirements of the State of Nagaland to meet the requirements of the State of Nagaland as a whole', 'to the Government of Nagaland to meet the requirements of the State of Nagaland as a whole', 'acts/013.pdf, page 3'),
        ('advice of the Chief Minister, and the Chief Minister', 'advice of the Chief Minister and the Chief Minister', 'acts/013.pdf, page 4'),
        ('shall deal with and have, direct access to the Governor on all matters', 'shall deal with, and have direct access to the Governor on, all matters', 'acts/013.pdf, page 4'),
        ('foregoing provision of this clause the final decision', 'foregoing provisions of this clause, the final decision', 'acts/013.pdf, page 4'),
        ('(g) in article 54 and 55', '(g) in articles 54 and 55', 'acts/013.pdf, page 4'),
        ('the members or members of the Legislative Assembly of Nagaland', 'the members or member of the Legislative Assembly of Nagaland', 'acts/013.pdf, page 4'),
        ('for the word “sixty”, the words “forty-six”', 'for the word ‘sixty’, the words ‘forty-six’', 'acts/013.pdf, page 5'),
        ('the Kohima and Mokokchung district;', 'the Kohima and Mokokchung districts.', 'acts/013.pdf, page 5'),
    ],
    14: [
        ('for the purpose of article 368', 'for the purposes of article 368', 'acts/014.pdf, page 6'),
        ('amending this Constitution”.', 'amending this Constitution.”', 'acts/014.pdf, page 6'),
    ],
    26: [
        ('Notwithstanding anything, in this Constitution', 'Notwithstanding anything in this Constitution', 'acts/026.pdf, page 1'),
        ('(a) The Prince, Chief', '(a) the Prince, Chief', 'acts/026.pdf, page 1'),
        ('are extinguished and, accordingly the Ruler', 'are extinguished and accordingly the Ruler', 'acts/026.pdf, page 2'),
        ('as the case may be, successor of such Ruler', 'as the case may be, the successor of such Ruler', 'acts/026.pdf, page 2'),
        ('any sum as privy purse”.', 'any sum as privy purse.”', 'acts/026.pdf, page 2'),
    ],
    32: [
        ('may, in particular—', 'may, in particular,—', 'acts/032.pdf, page 2'),
        ('in a civil service of, of any class or classes or civil posts under the State into', 'in a civil service of, or any class or classes of civil posts under, the State into', 'acts/032.pdf, page 2'),
        ('[including any jurisdiction, power and authority] which immediately before', '[including any jurisdiction, power and authority which immediately before', 'acts/032.pdf, page 2'),
        ('or by any tribunal or other authority as may be specified in the order with respect to the following matters', 'or by any tribunal or other authority] as may be specified in the order with respect to the following matters', 'acts/032.pdf, page 2'),
        ('to such class or classes of posts in a civil service of the State, or', 'to such class or classes of posts in any civil service of the State, or', 'acts/032.pdf, page 2'),
        ('posts in any civil services of the State', 'posts in any civil service of the State', 'acts/032.pdf, page 3'),
        ('such supplemental, incidental, and consequential provisions', 'such supplemental, incidental and consequential provisions', 'acts/032.pdf, page 3'),
        ('the jurisdiction, power of authority of, or', 'the jurisdiction, power or authority of, or', 'acts/032.pdf, page 3'),
        ('the Administrative Tribunal, is not necessary', 'the Administrative Tribunal is not necessary', 'acts/032.pdf, page 3'),
        ('(9) Notwithstanding any judgement, decree', '(9) Notwithstanding any judgment, decree', 'acts/032.pdf, page 4'),
        ('tribunal or other authority—', 'tribunal or other authority,—', 'acts/032.pdf, page 4'),
        ('promotion or transfer, of any person—', 'promotion or transfer of any person—', 'acts/032.pdf, page 4'),
        ('any local authority within the State of Hyderabad', 'any local authority within, the State of Hyderabad', 'acts/032.pdf, page 4'),
    ],
    38: [
    ],
    39: [
        ('Parliament of a person, who holds the office of Prime Minister', 'Parliament of a person who holds the office of Prime Minister', 'acts/039.pdf, page 2'),
        ('after such election: shall be called in question', 'after such election; shall be called in question', 'acts/039.pdf, page 2'),
        ('such election Petition shall abate', 'such election petition shall abate', 'acts/039.pdf, page 2'),
        ('contained in this Constitution”.', 'contained in this Constitution.”.', 'acts/039.pdf, page 3'),
    ],
    44: [
        ('making a judgement, decree', 'making a judgment, decree', 'acts/044.pdf, page 5'),
        ('of such judgement, decree', 'of such judgment, decree', 'acts/044.pdf, page 5'),
        ('clause (1) of article 134—', 'clause (1) of article 134,—', 'acts/044.pdf, page 5'),
        ('after such passing or making the question', 'after such passing or making, the question', 'acts/044.pdf, page 5'),
        ('in respect of that case”.', 'in respect of that case.”.', 'acts/044.pdf, page 5'),
        ('save by authority of law”.', 'save by authority of law.”.', 'acts/044.pdf, page 8'),
    ],
    46: [
        ('referred to in sub-clauses (b), (c) or sub-clause (d) of clause (29A) of article 366;', 'referred to in sub-clause (b), sub-clause (c) or sub-clause (d) of clause (29A) of article 366,', 'acts/046.pdf, page 2'),
        ('sale or purchase of, or consignment of goods', 'sale or purchase of, or consignment of, goods', 'acts/046.pdf, page 1'),
    ],
    53: [
        ('anything in this Constitution, (a) no Act', 'anything in this Constitution,— (a) no Act', 'acts/053.pdf, page 1'),
    ],
    55: [
        ('Notwithstanding anything in this Constitution—', 'Notwithstanding anything in this Constitution,—', 'acts/055.pdf, page 1'),
        ('his individual judgement as to the action', 'his individual judgment as to the action', 'acts/055.pdf, page 2'),
        ('his individual judgement, the decision', 'his individual judgment, the decision', 'acts/055.pdf, page 2'),
        ('his individual judgement:', 'his individual judgment:', 'acts/055.pdf, page 2'),
    ],
    56: [
        ('not less than thirty members”.', 'not less than thirty members.”.', 'acts/056.pdf, page 2'),
    ],
    58: [
        ('the translation in Hindi language of every amendment', 'the translation in the Hindi language of every amendment', 'acts/058.pdf, page 2'),
    ],
    64: [
        ('State of Punjab.” (SIXTY-FIFTH AMENDMENT) ACT, 1990', 'State of Punjab.”.', 'acts/064.pdf, page 2'),
    ],
    65: [
        ('the non-acceptance, if any of any, of such recommendations', 'the non-acceptance, if any, of any of such recommendations', 'acts/065.pdf, page 3'),
    ],
    69: [
        ('(hereafter in this part referred to', '(hereafter in this Part referred to', 'acts/069.pdf, page 1'),
        ('(3) (a) Subject to the provisions of the Constitution, the Legislative Assembly', '(3) (a) Subject to the provisions of this Constitution, the Legislative Assembly', 'acts/069.pdf, page 2'),
        ('with respect to any matter, whether passed before', 'with respect to any matter is repugnant to any provision of a law made by Parliament with respect to that matter, whether passed before', 'acts/069.pdf, page 2'),
        ('other than made by the Legislative Assembly', 'other than a law made by the Legislative Assembly', 'acts/069.pdf, page 2'),
        ('made by Parliament, or as the case may be, such earlier law', 'made by Parliament, or, as the case may be, such earlier law', 'acts/069.pdf, page 2'),
        ('Provided that, if any such law', 'Provided that if any such law', 'acts/069.pdf, page 2'),
        ('not more than ten per cent of the total', 'not more than ten per cent. of the total', 'acts/069.pdf, page 2'),
        ('Parliament may by law, make provisions', 'Parliament may, by law, make provisions', 'acts/069.pdf, page 3'),
        ('the Union Territory of Pondicherry', 'the Union territory of Pondicherry', 'acts/069.pdf, page 3'),
        ('subject to such conditions may be specified', 'subject to such conditions as may be specified', 'acts/069.pdf, page 3'),
    ],
    73: [
        ('the territorial area of Panchayat;', 'the territorial area of a Panchayat;', 'acts/073.pdf, page 2'),
        ('may, by law provide.', 'may, by law, provide.', 'acts/073.pdf, page 2'),
        ('by Law, provide for the representation:—', 'by law, provide for the representation—', 'acts/073.pdf, page 2'),
        ('Panchayat area and, for this purpose', 'Panchayat area and; for this purpose', 'acts/073.pdf, page 2'),
        ('the members of the House, of the People, and the members', 'the members of the House of the People and the members', 'acts/073.pdf, page 3'),
        ('to vote in the meetings of a Panchayat.', 'to vote in the meetings of the Panchayats.', 'acts/073.pdf, page 3'),
        ('(b) the Scheduled Tribes; in every Panchayat', '(b) the Scheduled Tribes, in every Panchayat', 'acts/073.pdf, page 3'),
        ('so reserved shall bear as nearly as may be,', 'so reserved shall bear, as nearly as may be,', 'acts/073.pdf, page 3'),
        ('or of the Scheduled Tribes in the Panchayat area bears', 'or of the Scheduled Tribes in that Panchayat area bears', 'acts/073.pdf, page 3'),
        ('of that area and such seats may be allotted to different constituencies', 'of that area and such seats may be allotted by rotation to different constituencies', 'acts/073.pdf, page 3'),
        ('the Scheduled Castes, or as the case may be, the Scheduled Tribes', 'the Scheduled Castes or, as the case may be, the Scheduled Tribes', 'acts/073.pdf, page 3'),
        ('in the State or the Scheduled Tribes in the State', 'in the State or of the Scheduled Tribes in the State', 'acts/073.pdf, page 4'),
        ('Provided further that no less than one-third', 'Provided further that not less than one-third', 'acts/073.pdf, page 4'),
        ('(2) No Amendment of any law', '(2) No amendment of any law', 'acts/073.pdf, page 4'),
        ('immediately before such Amendment,', 'immediately before such amendment,', 'acts/073.pdf, page 4'),
        ('its duration specified in clause (1):', 'its duration specified in clause (1);', 'acts/073.pdf, page 4'),
        ('for constituting the Panchayats for such period.', 'for constituting the Panchayat for such period.', 'acts/073.pdf, page 4'),
        ('under clause (1) had not been so dissolved.', 'under clause (1) had it not been so dissolved.', 'acts/073.pdf, page 4'),
        ('for being chosen as, and for being a member of Panchayat—', 'for being chosen as, and for being, a member of a Panchayat—', 'acts/073.pdf, page 4'),
        ('(a) If he is so disqualified', '(a) if he is so disqualified', 'acts/073.pdf, page 4'),
        ('for the purpose of elections to the Legislature', 'for the purposes of elections to the Legislature', 'acts/073.pdf, page 4'),
        ('attained the age of twenty-one years.', 'attained the age of twenty-one years;', 'acts/073.pdf, page 4'),
        ('Subject to the provisions of the Constitution, the Legislature', 'Subject to the provisions of this Constitution, the Legislature', 'acts/073.pdf, page 5'),
        ('constitution of such funds for crediting', 'constitution of such Funds for crediting', 'acts/073.pdf, page 5'),
        ('at the expiration of every fifty year', 'at the expiration of every fifth year', 'acts/073.pdf, page 5'),
        ('divided between them under this part', 'divided between them under this Part', 'acts/073.pdf, page 5'),
        ('between the Panchayats at the levels of their', 'between the Panchayats at all levels of their', 'acts/073.pdf, page 5'),
        ('by the Governor in the interest of sound finance', 'by the Governor in the interests of sound finance', 'acts/073.pdf, page 6'),
        ('may by rule determine;', 'may by rule determine:', 'acts/073.pdf, page 6'),
        ('as if the reference, to the Governor of a State', 'as if the references to the Governor of a State', 'acts/073.pdf, page 6'),
        ('article 239 and reference to the Legislature', 'article 239 and references to the Legislature', 'acts/073.pdf, page 7'),
        ('referred to in clause (2) of article 244.', 'referred to in clause (2), of article 244.', 'acts/073.pdf, page 7'),
        ('(2) Nothing in this part shall apply', '(2) Nothing in this Part shall apply', 'acts/073.pdf, page 7'),
        ('(b) the Hill Areas in the State of Manipur', '(b) the hill areas in the State of Manipur', 'acts/073.pdf, page 7'),
        ('(4) Notwithstanding anything in this Constitution—', '(4) Notwithstanding anything in this Constitution,—', 'acts/073.pdf, page 7'),
        ('amended or repealed by the competent Legislature', 'amended or repealed by a competent Legislature', 'acts/073.pdf, page 7'),
        ('expiration of their duration unless sooner dissolved', 'expiration of their duration, unless sooner dissolved', 'acts/073.pdf, page 7'),
        ('Notwithstanding anything in this Constitution —', 'Notwithstanding anything in this Constitution,—', 'acts/073.pdf, page 8'),
        ('with respect to all matters relating to, or in connection with, election to the Panchayats', 'with respect to all matters relating to, or in connection with, elections to the Panchayats', 'acts/073.pdf, 243K(4)'),
    ],
    74: [
        ('unless the context otherwise requires—', 'unless the context otherwise requires,—', 'acts/074.pdf, page 1'),
        ('(d) “Municipality” means the territorial area', '(d) “Municipal area” means the territorial area', 'acts/074.pdf, page 2'),
        ('in every State—', 'in every State,—', 'acts/074.pdf, page 2'),
        ('from a rural area to an urban area, (b) a Municipal Corporation for a smaller urban area, and', 'from a rural area to an urban area; (b) a Municipal Council for a smaller urban area; and', 'acts/074.pdf, page 2'),
        ('proposed to be provided by industrial establishment', 'proposed to be provided by an industrial establishment', 'acts/074.pdf, page 2'),
        ('by direct election form the territorial constituencies', 'by direct election from the territorial constituencies', 'acts/074.pdf, page 2'),
        ('and for this purpose to be known as wards.', 'and for this purpose each Municipal area shall be divided into territorial constituencies to be known as wards.', 'acts/074.pdf, page 2'),
        ('experience in Municipal administration.', 'experience in Municipal administration;', 'acts/074.pdf, page 2'),
        ('the Chairpersons of the Committee constituted under clause (5) of article', 'the Chairpersons of the Committees constituted under clause (5) of article 243S:', 'acts/074.pdf, page 3'),
        ('election of the Chairperson of Municipality.', 'election of the Chairperson of a Municipality.', 'acts/074.pdf, page 3'),
        ('the seats in Wards Committee shall be filled', 'the seats in a Wards Committee shall be filled', 'acts/074.pdf, page 3'),
        ('shall be Chairperson of that Committee.', 'shall be the Chairperson of that Committee.', 'acts/074.pdf, page 3'),
        ('reservation of seats under clause (1) and (2)', 'reservation of seats under clauses (1) and (2)', 'acts/074.pdf, page 4'),
        ('Provided that a Municipality, shall be given', 'Provided that a Municipality shall be given', 'acts/074.pdf, page 4'),
        ('a Municipality shall be completed—', 'a Municipality shall be completed,—', 'acts/074.pdf, page 4'),
        ('for being chosen as and for being a member of a Municipality', 'for being chosen as, and for being, a member of a Municipality', 'acts/074.pdf, page 4'),
        ('become subject to any disqualifications mentioned', 'become subject to any of the disqualifications mentioned', 'acts/074.pdf, page 5'),
        ('may be assigned to or appropriated by the Municipalities', 'may be assigned to, or appropriated by, the Municipalities', 'acts/074.pdf, page 6'),
        ('(iii) the grant-in-aid to the Municipalities', '(iii) the grants-in-aid to the Municipalities', 'acts/074.pdf, page 6'),
        ('(2) Subject to the provisions of the Constitution, the Legislature', '(2) Subject to the provisions of this Constitution, the Legislature', 'acts/074.pdf, page 6'),
        ('having a Legislative Assembly, to the Legislative Assembly:', 'having a Legislative Assembly, to that Legislative Assembly:', 'acts/074.pdf, page 6'),
        ('direct that the provisions of the Part shall apply', 'direct that the provisions of this Part shall apply', 'acts/074.pdf, page 6'),
        ('in every Metropolitan area, a Metropolitan Planning Committee', 'in every Metropolitan area a Metropolitan Planning Committee', 'acts/074.pdf, page 8'),
        ('coordination for the Meteropolitan area', 'coordination for the Metropolitan area', 'acts/074.pdf, page 8'),
        ('in preparing the draft development plan—', 'in preparing the draft development plan,—', 'acts/074.pdf, page 8'),
        ('as the Governor may, by order specify.', 'as the Governor may, by order, specify.', 'acts/074.pdf, page 8'),
        ('by the Legislative Assembly of the State or, in the case', 'by the Legislative Assembly of that State or, in the case', 'acts/074.pdf, page 9'),
        ('Notwithstanding anything in this Constitution—', 'Notwithstanding anything in this Constitution,—', 'acts/074.pdf, page 9'),
        ('the allotment of seats of such constituencies made', 'the allotment of seats to such constituencies, made', 'acts/074.pdf, 243ZG(a)'),
    ],
}


def fix_act(act, text):
    for bad, good, _ in ACT_FIX.get(act, []) + ACT_FIX_GAZ.get(act, []):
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
        text = re.sub(r'\s*\b(?:CONSTITUTION AMENDMENT IN INDIA|AMENDMENT IN INDIA|CONSTITUTION AMENDMENT)\b\s*', ' ', text)
        return re.sub(r'\s*\([A-Z -]+ AMENDMENT\)\s+ACT, \d{4}(?=\s)', '', text)   # the next Act's title, run on (38th, s. 7)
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
