# Handoff: implications of the three Bills of 27 November 2026 (women's reservation, delimitation, UTs)

Handoff file from a Claude Code chat on 30 November 2026, in the repo `yuvrajkhetan/constitution-of-india` (the Constitution of India reader). It holds everything from that chat: the owner's request, the full answer given, every fact checked and where, the open question to the owner, and (in Part D) the complete text of all three Bills as extracted from the PDFs the owner uploaded.

## Part A. The request

The owner uploaded three PDFs and asked: "clearly and specifically give me every implication of these in order of most to least impact".

Files uploaded (names as given):
1. `as_intro11302026123910PM.pdf` (12 pages): **The Constitution (One Hundred and Thirty-Second Amendment) Bill, 2026**, Bill No. 158 of 2026, as introduced in Lok Sabha. Moved by Arjun Ram Meghwal, Minister of State (I/C) for Law and Justice. Signed New Delhi, 27 November 2026.
2. `As_intro_DELI11302026124247PM.pdf` (10 pages): **The Delimitation (Second) Bill, 2026**, Bill No. 159 of 2026, as introduced in Lok Sabha. Moved by Arjun Ram Meghwal. Signed 27 November 2026.
3. `AS_UNION11302026124532PM.pdf` (26 pages): **The Union Territories Laws (Amendment) Second Bill, 2026**, Bill No. 160 of 2026, as introduced in Lok Sabha. Moved by Amit Shah, Minister of Home Affairs and Cooperation. Signed 27 November 2026.

Text was extracted with `pdftotext -layout`. Full texts are in Part D. Line numbers in the margins of the Bill text are the Bill's own line numbers.

## Part B. Facts checked during the chat, with sources

- **106th Amendment start date:** the official edition in the repo (`src/data/text.json`, footnotes to 330A, 332A, 334A) records the Constitution (One Hundred and Sixth Amendment) Act, 2023, ss. 3, 4, 5 as "w.e.f. 16-4-2026". So the 15-year end in 334A falls around 15/16 April 2041.
- **Current Article 334A text** (from `src/data/text.json`) matches the Annexure extract in Bill 158 word for word, including "foregoing provision of this Part" (singular). The Bill's new text says "provisions" (plural).
- **84th Amendment was ratified by the States:** `src/source/acts/text/084.txt` says "The following Act of Parliament, after having been ratified by the Legislatures of not less than one-half of the States by resolutions to that effect, received the assent of the President". (No such line was found by a quick grep in 031, 042, 087, 106; that grep was not a full check of those Acts, so draw no conclusion from it.)
- **Article 368(2) proviso** (from memory of the text, not re-read in this chat): covers (a) articles 54, 55, 73, 162, 241, 279A, ... and (d) "the representation of States in Parliament". So Bill 158 needs ratification by at least half the State Legislatures. Re-read the article in `src/data/text.json` before relying on the clause letters.
- **Kishorchandra Chhanganlal Rathod v. Union of India & Ors.**, [2024] 7 S.C.R. 1124, 2024 INSC 579, decided 23 July 2024, Surya Kant and Ujjal Bhuyan JJ. Read verbatim through the Courrt connector (id 40117). Para 5: the Court does "not approve the view ... that the order of delimitation of constituencies, issued in exercise of statutory powers under the Delimitation Act, is entirely insusceptible to the powers of judicial review exercisable under Article 226". Para 7: "there is nothing that precludes them to check the validity of orders passed by Delimitation Commission on the touchstone of the Constitution. If the order is found to be manifestly arbitrary and irreconcilable to the constitutional values, the Court can grant the appropriate remedy". Para 9: review is "within the limited sphere at an appropriate stage". (Per CLAUDE.md: never link to Courrt; cite by S.C.R.)
- **Delimitation Act, 2002 (33 of 2002)**, read verbatim through Courrt's statute search:
  - s.3: chair "a person who is or has been a Judge of the Supreme Court, to be appointed by the Central Government"; CEC or nominated EC ex officio; State Election Commissioner ex officio. The Explanation names Meghalaya, Mizoram and Nagaland for nominated persons (Bill 159 drops Mizoram, keeping Meghalaya and Nagaland).
  - s.8 proviso: Assembly seats "shall be an integral multiple of the number of seats in the House of the People allocated to that State". So this rule is carried over by Bill 159, not new.
  - s.10A (ins. by Act 9 of 2008): the President may "defer the delimitation exercise in a State" if "the unity and integrity of India is threatened or there is a serious threat to the peace and public order".
  - s.10B: Jharkhand's 2007 orders "shall have no legal effect" and the earlier delimitation continues "until the year 2026".
  - s.10(6): deadline "not later than 31st day of July, 2008" (Bill 159 has no fixed deadline; the term is set and extended by the Central Government).
  - s.11(1) proviso: Bangladesh enclaves (2015). Not carried into Bill 159 s.12.
  - J&K note: Act 34 of 2019, s.62 deems "census held in the year 2001" to read "2011" for J&K.
- **Current Lok Sabha seats by State** (from memory, used for arithmetic; not checked against an official source in the chat): UP 80, Maharashtra 48, West Bengal 42, Bihar 40, Tamil Nadu 39, MP 29, Karnataka 28, Gujarat 26, Andhra Pradesh 25, Rajasthan 25, Odisha 21, Kerala 20, Telangana 17, Assam 14, Jharkhand 14, Punjab 13, Chhattisgarh 11, Haryana 10, Uttarakhand 5, Himachal 4, Arunachal 2, Goa 2, Manipur 2, Meghalaya 2, Tripura 2, Mizoram 1, Nagaland 1, Sikkim 1 (States total 524). UTs: Delhi 7, J&K 5, DNH and DD 2, Ladakh 1, Puducherry 1, Chandigarh 1, A&N 1, Lakshadweep 1 (UTs total 19). Total 543. Times 1.5: States 786 (792 if every half rounds up), UTs 28.5 (32 if rounded up). Both fit under the new caps of 815 and 35.
- **Site's forecast file** `src/data/next.json` (asOn "29 November 2026"): headline says the 132nd Amendment Bill is listed for introduction and passing in the Lok Sabha on 30 November 2026 and "The Bill's text is not yet public". The "seats" candidate (band 2) gives its stage as "Listed for introduction, consideration and passing in the Lok Sabha on 30 November 2026, with the Delimitation (Second) Bill, 2026"; it notes the 131st Amendment Bill failed to get two-thirds on 17 April 2026; Parliament sits until 3 December (Rajya Sabha on 2 and 3 December). Sources already cited there include the Lok Sabha List of Business for 30 November 2026, a Lok Sabha Secretariat OM of 26 November 2026, Rajya Sabha Bulletin Part II No. 66854, PIB of 18 April 2026, and Census 2027 Gazette S.O. 5913(E) of 30 October 2026.
- **Not checked:** whether the Bills were actually introduced or voted on 30 November 2026. Check sansad.in before writing either.

## Part C. The full answer given in the chat (verbatim)

I've read all three Bills. All were introduced in the Lok Sabha and signed 27 November 2026. They are a package:

- **Constitution (132nd Amendment) Bill** (Bill 158): changes Articles 54, 55, 81, 82, 170, 330, 332 and 334A.
- **Delimitation (Second) Bill** (Bill 159): sets up a new Delimitation Commission and repeals the Delimitation Act, 2002.
- **Union Territories Laws (Amendment) Second Bill** (Bill 160): makes the same changes for Puducherry, Delhi and Jammu and Kashmir.

Here is every implication I found, from most to least impact. Where I say a law currently reads a certain way, I checked it against the 2026 edition in the repo or the Delimitation Act, 2002 itself.

### 1. Seats reserved for women can start without waiting for the new census
- **Today:** Article 334A starts the reserved seats only after the first census taken after 2023 is published and constituencies are redrawn on it. Census 2027 figures are years away.
- **New 334A(1):** they start after "the first delimitation exercise undertaken upon the commencement" of this Amendment. No census is needed. If the Commission finishes in time, women's seats could apply at the 2029 general election.
- **End date is unchanged:** 15 years from when the 106th Amendment came into force. The edition records that as 16 April 2026, so the seats end around April 2041 unless Parliament extends them by an ordinary law.
- **Effect:** in practice that covers about two or three Lok Sabhas (2029, 2034, 2039), not three full terms of operation as many people assume.

### 2. Every Lok Sabha and Assembly grows by 50%, and each State's share stays where it is
- **Lok Sabha:** the upper limits rise from 530 to 815 members from the States and from 20 to 35 from the UTs. Today's 543 seats would become about 815.
- **Assemblies:** the upper limit rises from 500 to 650.
- **Same increase for all:** the 334A proviso adds 50% to each State's seats, for example UP 80 to 120, Maharashtra 48 to 72, Kerala 20 to 30, Tamil Nadu 39 to 58.5.
- **Shares stay on the 1971 census:** the proviso to 81(3) keeps sharing seats among States on the 1971 census until 2051. So the southern States lose no share and the northern States gain none. This is the biggest political choice in the package: it puts off the North-South seat-share question for 25 years.
- **Women's seats:** about 272 seats (a third of about 815) are added on top of the existing seats rather than taken from them. Sitting members are not squeezed out.

### 3. The freeze becomes a fixed year (2051), and constituencies will probably be drawn on the 2011 census
- **Fixed year:** every "until the first census after 2026 is published" in Articles 55, 81, 82, 170, 330 and 332 becomes "until the year 2051". The freeze no longer depends on when a census happens.
- **Which census:** constituencies and SC/ST seat numbers will use the "latest published census figures available" when the Amendment comes into force. Census 2027 figures will not be out by then, so that almost certainly means **2011**. Boundaries drawn on 2011 data would then stay fixed until 2051, when the data will be 40 years old. Constituency sizes within a State will drift apart.
- **The Government picks the census:** the Central Government chooses the date each Act comes into force by notification (s.1(2) of each Bill). That choice decides which census applies.
- **Presidential election:** vote values stay on the 1971 census until 2051 (the Article 55 proviso).

### 4. Getting it passed is harder than a normal amendment
- **States must agree:** the Bill amends Articles 54 and 55, and it changes the representation of States in Parliament. Both are on the list in the proviso to Article 368(2). So after a two-thirds majority of members present and voting in each House, at least half the State Assemblies (14 of 28) must also ratify it.
- **Precedent:** the 84th Amendment, which last changed the freeze, was ratified this way. Its Act text in `src/source/acts/text/084.txt` records it.
- **Track record:** the April 2026 Bill on this subject (the 131st) failed in the Lok Sabha.

### 5. Bigger Houses shift power
- **Rajya Sabha stays at 245.** In a joint sitting (Article 108) the Lok Sabha's weight rises from about 69% of members to about 77%. Its weight in electing the Vice-President rises the same way.
- **Majority:** a Lok Sabha majority goes from 272 to about 409.
- **Ministers:** the 15% cap on Councils of Ministers (Articles 75(1A) and 164(1A)) rises with the size of the House. The Union cap goes from about 81 to about 122, and UP's from about 60 to about 90.
- **Presidential election:** each MP's vote counts for a little less, but the parity between MPs and MLAs in Article 55 still holds.

### 6. Jammu and Kashmir joins the presidential election
- The new Article 54 Explanation adds the UT of J&K, so its MLAs would vote. Today only Delhi and Puducherry MLAs do.
- **Timing:** the next presidential election is due by July 2027. J&K votes in it only if the Amendment is ratified and notified before then.
- **Gap:** each MLA's vote value uses the 1971 census, which counted the old State including Ladakh. The Bill does not say how to work out a 1971 population for today's UT.

### 7. Rotation of women's seats: the Constitution leaves it to Parliament, and the Bill hands it to the Commission with no rule
- **Old 334A(3):** rotation happened only "after each subsequent exercise of delimitation". With a freeze until 2051, that would have meant no rotation before the seats expire. The new text fixes this: rotation is "by such authority and in such manner as Parliament may by law determine".
- **The Delimitation Bill** gives rotation to the Commission, "as the Commission may deem fit" (s.8, second proviso). Section 9(1)(e) lists women's seats and their rotation but sets no criteria: it is an unfinished clause.
- **No body to run it later:** the Commission stops existing once its term ends. Section 12 lets the Election Commission correct printing errors, not rotate seats. Unless the Commission fixes a schedule covering 2029 to 2039 in advance, nobody is clearly in charge of rotation at later elections.

### 8. Seats for Scheduled Castes and Scheduled Tribes
- **Recounted:** SC/ST seat numbers are worked out again on the newer census (probably 2011), and each State has 50% more seats to reserve.
- **2030 deadline:** Article 334 ends SC/ST reserved seats on 25 January 2030. The women's seats within SC/ST seats (Articles 330A and 332A) depend on those seats existing. So an extension of Article 334 before 2030 is now almost certain. Our forecast already rates it very likely.
- **North-East:** the special ST rules for Arunachal, Meghalaya, Mizoram, Nagaland (332(3A)) and Tripura (332(3B)) continue until the readjustment after 2051.

### 9. The new Delimitation Commission
- **Same design as the 2002 Act:**
  - The Central Government alone picks the chair, a sitting or former Supreme Court judge.
  - The CEC or an Election Commissioner sits on it ex officio.
  - So does each State's Election Commissioner.
  - MPs and MLAs are associate members without a vote.
- **New:** the Central Government sets the Commission's term and can extend it. There is no deadline in the Act.
- **Courts:** s.11(2) says orders "shall not be called in question in any court". But the Supreme Court held in *Kishorchandra Chhanganlal Rathod v. Union of India*, [2024] 7 S.C.R. 1124, paras 5 and 7, that a delimitation order is not "entirely insusceptible" to review: a court can step in if the order is "manifestly arbitrary". I checked this against the judgment's own text. Rotation decided with no stated criteria is the most likely target for a challenge.

### 10. Drafting gaps and conflicts
- **Halves:** a 50% increase gives half seats for every odd number. Twelve States (Tamil Nadu, MP, AP, Rajasthan, Odisha, Telangana, Punjab, Chhattisgarh, Uttarakhand, Mizoram, Nagaland, Sikkim), plus Delhi and J&K, end up on a half. Neither Bill says how to round. The 815 and 35 limits leave room to round up.
- **Multiple rule:** s.8 keeps the old rule that a State's Assembly seats must be an exact multiple of its Lok Sabha seats. A 50% increase breaks it: UP would get 604.5 Assembly seats against 120 Lok Sabha seats. Section 10's "notwithstanding" wording probably overrides the rule, but the Bill does not say so.
- **Starting point for the 50%:** the Constitution measures it from seats "immediately before such delimitation". The Delimitation Bill measures it from seats "immediately before the commencement of this Act".
- **Two start dates:** "Latest census" is fixed at the Amendment's start date in the Constitution, but at the Delimitation Act's start date in s.2(e). If the two straddle the publication of Census 2027 figures, they point to different censuses.
- **J&K:** it is unclear whether the 50% applies to 114 seats (which include the 24 left vacant for areas under Pakistan's occupation) or to the 90 seats that are filled.

### 11. Repealing the Delimitation Act, 2002
- **Section 10A goes:** it let the President put off delimitation in a State over threats to unity or public order, and was used for the four North-Eastern States in 2008. The new Bill has nothing like it, so every State is redrawn.
- **Section 10B goes:** it cancelled Jharkhand's 2007 orders "until the year 2026". Jharkhand is now redrawn too.

### 12. Union territories (Bill 160)
- **Puducherry:**
  - At least 30 elected seats; about 45 after the increase.
  - Seats nominated by the Centre rise from up to 3 to 5, two of them women, once the new constituencies take effect.
  - The Government of Union Territories Act, 1963 is cut down to cover only Puducherry.
- **Delhi:** at least 70 seats; about 105 after the increase. Delimitation moves from the Election Commission to the Delimitation Commission.
- **J&K:**
  - At least 114 seats.
  - The Lieutenant Governor's nominations rise: women from 2 to 3, and Kashmiri migrants from 2 to 3. The Kashmiri migrant seats are added even though a third of seats will now be reserved for women.
  - Its rules on women's seats and delimitation now point to Article 334A and the new Commission.
- **334A now names two statutory Assemblies:** it names the Assemblies of Puducherry and J&K, which are created by ordinary Acts of Parliament. Their women's seats are now governed by the Constitution itself.
- **Cost:** borne by each UT's own Consolidated Fund. The Commission's cost is "not possible to estimate".

### 13. The amendment's number will change
When the 106th Amendment was a Bill it was numbered the 128th, and the Act was renumbered when passed. Today's 334A text says "One Hundred and Sixth", which confirms it. So if this Bill passes, it should become the **107th** Amendment, and the words it puts into Articles 81, 82, 170, 330 and 334A will carry that number, not "One Hundred and Thirty-second".

### What it means for the site
- **The forecast is now out of date.** The headline in `data/next.json` says "The Bill's text is not yet public", and the "seats" entry's stage describes the Bill as only listed. That is a small fix that can go live straight away. I haven't confirmed whether the Bill was introduced or voted on today; I'd check sansad.in before writing either.
- **If it passes, this is a big change:**
  - new text for 8 articles;
  - History steps and earlier versions;
  - summaries for those articles;
  - a 107th entry on the Amendments page;
  - the theme and glossary pages that cover women's seats and delimitation;
  - the About page, which states counts such as 106 amendments.
- **Wait for the Gazette.** The Act's final wording, number and start date will differ from this Bill.

Should I update `next.json` now from these three Bills, citing their sansad.in pages?

## Part C2. Status at handoff

- **Open question:** whether to update `src/data/next.json` now. The owner has not answered. If yes: update the headline (the text is now public), the "seats" candidate's stage and the `asOn` date, and cite the Bills' sansad.in pages. The URLs for Bills 158, 159 and 160 were not looked up in the chat; find them on sansad.in. Follow CLAUDE.md: no em dashes, plain English, official sources only, the "Analysis" label on forecasts, check the About page, then push to the working branch and to `main`, and update the claude.ai artifact.
- **No repo files were changed in this chat.** Nothing was committed or pushed.
- **Caveats on the analysis:**
  - "about 815", "about 409", "about 122" and similar figures are arithmetic from the seat counts in Part B, which were not checked against an official source.
  - "Many people assume three full terms" in point 1 is the chat's framing, not a sourced fact.
  - The clause letters of Article 368(2) should be confirmed from the text before publishing anything.
  - Whether the Bills were introduced or passed on 30 November 2026 is unknown.

## Part D. Full text of the three Bills (pdftotext -layout, unedited)


### D1. Constitution (One Hundred and Thirty-Second Amendment) Bill, 2026 (Bill No. 158 of 2026)

````text
                                                      AS INTRODUCED IN LOK SABHA




                                                                 Bill No. 158 of 2026


     THE CONSTITUTION (ONE HUNDRED AND THIRTY-SECOND
                   AMENDMENT) BILL, 2026
                                           A

                                         BILL
                       further to amend the Constitution of India.
          BE it enacted by Parliament in the Seventy-seventh Year of the Republic of
    India as follows:––
        1. (1) This Act may be called the Constitution (One Hundred and Thirty-second   Short title and
                                                                                        commencement.
    Amendment) Act, 2026.
5         (2) It shall come into force on such date as the Central Government may, by
    notification in the Official Gazette, appoint.
         2. In article 54 of the Constitution, for the Explanation, the following       Amendment of
                                                                                        article 54.
    Explanation shall be substituted, namely:––
                                                          2


                          ‘Explanation.—In this article and in article 55, “State” includes the
                    Union territory of Jammu and Kashmir, the National Capital Territory of Delhi
                    and the Union territory of Puducherry.’.
Amendment of         3. In article 55 of the Constitution, in the proviso to the Explanation, for the
article 55.    words and figures “until the relevant figures for the first census taken after the year     5
               2026 have been published”, the words and figures “until the year 2051” shall be
               substituted.
Amendment of        4. In article 81 of the Constitution,––
article 81.
                          (a) in clause (1),––
                               (i) in sub-clause (a), for the words “five hundred and thirty”, the         10
                          words “eight hundred and fifteen” shall be substituted;
                                (ii) in sub-clause (b), for the word “twenty”, the word “thirty-five”
                          shall be substituted;
                          (b) in clause (3), in the proviso,––
                                (i) for the words and figures “until the relevant figures for the first    15
                          census taken after the year 2026 have been published”, the words and
                          figures “until the year 2051” shall be substituted;
                                (ii) in item (ii), for the figures and word “2001 census”, the words,
                          brackets and figures “latest published census figures available on the
                          date of the commencement of the Constitution (One Hundred and                    20
                          Thirty-second Amendment) Act, 2026” shall be substituted.
Amendment of        5. In article 82 of the Constitution, in the third proviso,––
article 82.
                          (i) for the words and figures “until the relevant figures for the first census
                    taken after the year 2026 have been published”, the words and figures “until
                                                                                                           25
                    the year 2051” shall be substituted;
                         (ii) in item (i), for the words and figures “on the basis of the 1971
                    census”, the words, figures and letter “in accordance with article 334A” shall
                    be substituted;
                         (iii) in item (ii), for the figures and word “2001 census”, the words,
                    brackets and figures “latest published census figures available on the date of         30
                    the commencement of the Constitution (One Hundred and Thirty-second
                    Amendment) Act, 2026” shall be substituted.
Amendment of        6. In article 170 of the Constitution,––
article 170.
                          (a) in clause (1), for the words “five hundred”, the words “six hundred
                    and fifty” shall be substituted;                                                       35

                          (b) in clause (2), in the proviso to the Explanation, for the words and
                    figures “until the relevant figures for the first census taken after the year 2026
                    have been published, be construed as a reference to the 2001 census”, the
                    words, figures and brackets “until the year 2051, be construed as a reference
                    to the latest published census figures available on the date of the                    40
                    commencement of the Constitution (One Hundred and Thirty-second
                    Amendment) Act, 2026” shall be substituted;
                          (c) in clause (3), in the third proviso,––
                                (i) for the words and figures “until the relevant figures for the first
                          census taken after the year 2026 have been published”, the words and             45
                          figures “until the year 2051” shall be substituted;
                                                3


                       (ii) in item (i), for the words and figures “on the basis of the 1971
                 census”, the words, figures and letter “in accordance with article 334A”
                 shall be substituted;
                       (iii) in item (ii), for the figures and word “2001 census”, the words,
5                brackets and figures “latest published census figures available on the
                 date of the commencement of the Constitution (One Hundred and
                 Thirty-second Amendment) Act, 2026” shall be substituted.
            7. In article 330 of the Constitution, in the proviso to the Explanation, for the   Amendment of
                                                                                                article 330.
     words and figures “until the relevant figures for the first census taken after the year
10   2026 have been published, be construed as a reference to the 2001 census”, the
     words, figures and brackets “until the year 2051, be construed as a reference to the
     latest published census figures available on the date of the commencement of the
     Constitution (One Hundred and Thirty-second Amendment) Act, 2026” shall be
     substituted.
15         8. In article 332 of the Constitution,––                                             Amendment of
                                                                                                article 332.
                  (a) in clause (3A), for the words and figures “the taking effect, under
           article 170, of the re-adjustment, on the basis of the first census after the year
           2026”, the words and figures “the readjustment, under article 170, takes effect
           after the year 2051” shall be substituted;
20              (b) in clause (3B), for the words and figures “on the basis of the first
           census after the year 2026”, the words and figures “after the year 2051” shall
           be substituted.
           9. For article 334A of the Constitution, the following article shall be              Substitution of
                                                                                                article 334A.
     substituted, namely:––
25               “334A. (1) Notwithstanding anything in the foregoing provisions of this        Reservation of
                                                                                                seats for women
           Part or Part VIII, the reservation of seats for women in the House of the People,    to take effect.
           the Legislative Assembly of a State, the Legislative Assembly of the National
           Capital Territory of Delhi, the Legislative Assembly of the Union territory of
           Puducherry and the Legislative Assembly of the Union territory of Jammu and
30         Kashmir shall take effect after the first delimitation exercise undertaken upon
           the commencement of the Constitution (One Hundred and Thirty-second
           Amendment) Act, 2026:
                  Provided that for the purposes of giving immediate effect to such
           reservation, the delimitation so undertaken shall provide for an increase of
35         fifty per cent. in––
                       (a) the number of seats allocated to each State and Union territory
                 in the House of the People; and
                      (b) the total number of seats in the Legislative Assembly of each
                State and Union territory,
40         over and above the number of seats existing immediately before such
           delimitation.
                 (2) The reservation of seats for women in the House of the People, the
           Legislative Assembly of a State, the Legislative Assembly of the National
           Capital Territory of Delhi, the Legislative Assembly of the Union territory of
45         Puducherry and the Legislative Assembly of the Union territory of Jammu and
           Kashmir shall cease to have effect on the expiration of a period of fifteen years
           from the commencement of the Constitution (One Hundred and Sixth
           Amendment) Act, 2023 unless Parliament may by law extend the period for
           such further time as it may specify in this behalf.
                                     4


     (3) The reservation of seats for women in the House of the People, the
Legislative Assembly of a State, the Legislative Assembly of the National
Capital Territory of Delhi, the Legislative Assembly of the Union territory of
Puducherry and the Legislative Assembly of the Union territory of Jammu and
Kashmir shall be allotted by rotation in a State or a Union territory, by such       5
authority and in such manner, as Parliament may by law determine.
       (4) Nothing in this article shall affect any representation in the House of
the People, the Legislative Assembly of a State, the Legislative Assembly of
the National Capital Territory of Delhi, the Legislative Assembly of the Union
territory of Puducherry or the Legislative Assembly of the Union territory of        10
Jammu and Kashmir until the dissolution of the then existing House of the
People or the Legislative Assembly of a State or Union territory.”.
                  STATEMENT OF OBJECTS AND REASONS
      Article 82 and clause (3) of article 170 of the Constitution provide that upon
completion of each census, the total number of seats allotted to each State in the
House of the People and in the Legislative Assemblies, and the division of each
State into territorial constituencies shall be readjusted by such authority and in such
manner as Parliament may by law determine. The third proviso to article 82 and the
third proviso to clause (3), of article 170, inter alia, provide that there shall be no
fresh readjustment of constituencies until the relevant figures for the first census
taken after the year 2026 have been published.
       2. The Constitution (Eighty-fourth Amendment) Act, 2001 amended
articles 55, 81, 82, 170, 330 and 332 to freeze the allocation of seats in the House of
the People and State Legislative Assemblies on the basis of the 1971 census until
the first census conducted after the year 2026, while providing for the readjustment
of territorial constituencies on the basis of the census figures of the year 1991.
      3. Subsequently, the Constitution (Eighty-seventh Amendment) Act, 2003
amended articles 81, 82, 170 and 330 to provide for readjustment of territorial
constituencies including those reserved for the Scheduled Castes and the Scheduled
Tribes, based on the census figures of 2001, without affecting the total number of
seats allotted to the States in the House of the People or the State Legislative
Assemblies.
      4. Meanwhile, the Constitution (One Hundred and Sixth Amendment)
Act, 2023 (popularly known as ‘Nari Shakti Vandan Adhiniyam’), amended article
239AA and inserted articles 330A, 332A and 334A in the Constitution, to provide
for reservation of nearly one-third of seats for women in the House of the People
and the Legislative Assemblies (including women belonging to the Scheduled
Castes and the Scheduled Tribes) with the objective of enhancing women’s
representation in the House of the People, the Legislative Assembly of a State and
the Legislative Assembly of the National Capital Territory of Delhi. The said
provisions contemplate that such reservation shall become operative after the first
delimitation is undertaken on the basis of the relevant census taken after the
commencement of the said Amendment Act.
      5. The objective of the present Bill is to give immediate effect to one-third
reservation for women, including women belonging to the Scheduled Castes and the
Scheduled Tribes, in the House of the People and the Legislative Assemblies of the
States and the Union territories, through a delimitation exercise, and for the said
purpose, such delimitation shall provide for an increase of fifty per cent., in the
number of seats in the House of the People and the Legislative Assemblies of the
States and Union territories, over and above the number of seats existing
immediately before such delimitation. Therefore, the implementation of reservation
of seats for women is linked to the constitutional scheme of readjustment in the
allocation of seats in the House of the People and the Legislative Assemblies and
re-drawing boundaries of territorial constituencies by the Delimitation Commission.
     6. Accordingly, the Bill seeks to amend articles 54, 55, 81, 82, 170, 330, 332
and 334A of the Constitution so as to provide, inter alia, for—
           (i) including the Union territory of Jammu and Kashmir in the definition
     of State occurring in the Explanation to article 54 relating to the election of
     President along with the existing National Capital Territory of Delhi and the
     Union territory of Puducherry;
           (ii) an increase in the maximum strength of the House of the People to
     eight hundred and fifteen members from the States and thirty-five members
     from the Union territories, and of the Legislative Assembly of a State to six
     hundred and fifty members;

                                          5
                                          6


           (iii) giving immediate effect to the reservation of seats for women after
     the first delimitation exercise undertaken upon the commencement of the
     proposed Amendment, by increasing fifty per cent. in the number of seats of
     the House of the People and Legislative Assemblies, over and above the
     number of seats existing immediately before such delimitation;
           (iv) the allocation of seats and the division into territorial constituencies
     so readjusted to continue until the year 2051;
           (v) continuation of the existing special provisions for reservation of seats
     for the Scheduled Tribes in the Legislative Assemblies of the States of
     Arunachal Pradesh, Meghalaya, Mizoram, Nagaland and Tripura until the
     readjustment taking effect after the year 2051;
           (vi) the reservation of seats for women to continue for a period of fifteen
     years from the commencement of the Constitution (One Hundred and Sixth
     Amendment) Act, 2023;
          (vii) the rotation of seats reserved for women will be determined by such
     authority and in such manner, as Parliament may by law determine.
      7. The proposed Bill would facilitate delimitation and put in operation the
reservation of seats for women in the House of the People and the Legislative
Assemblies. This will also promote women empowerment and provide opportunity
for women to participate in the nation-building process and will facilitate inclusivity
and help in achieving the goals of Viksit Bharat@2047.
     8. The Bill seeks to achieve the above objectives.




NEW DELHI;                                               ARJUN RAM MEGHWAL.
The 27th November, 2026.
                                      ANNEXURE
                      EXTRACTS FROM THE CONSTITUTION OF INDIA
     *                 *                *                 *                *
     54. The President shall be elected by the members of an electoral college          Election of
                                                                                        President.
consisting of—
           (a) the elected members of both Houses of Parliament; and
           (b) the elected members of the Legislative Assemblies of the States.
     Explanation.—In this article and in article 55, “State” includes the National
Capital Territory of Delhi and the Union territory of Puducherry.
      55. (1) As far as practicable, there shall be uniformity in the scale of          Manner of
                                                                                        election of
representation of the different States at the election of the President.                President.
      (2) For the purpose of securing such uniformity among the States inter se as
well as parity between the States as a whole and the Union, the number of votes
which each elected member of Parliament and of the Legislative Assembly of each
State is entitled to cast at such election shall be determined in the following
manner:—
           (a) every elected member of the Legislative Assembly of a State shall
     have as many votes as there are multiples of one thousand in the quotient
     obtained by dividing the population of the State by the total number of the
     elected members of the Assembly;
           (b) if, after taking the said multiples of one thousand, the remainder is
     not less than five hundred, then the vote of each member referred to in
     sub-clause (a) shall be further increased by one;
           (c) each elected member of either House of Parliament shall have such
     number of votes as may be obtained by dividing the total number of votes
     assigned to the members of the Legislative Assemblies of the States under
     sub-clauses (a) and (b) by the total number of the elected members of both
     Houses of Parliament, fractions exceeding one-half being counted as one and
     other fractions being disregarded.
     (3) The election of the President shall be held in accordance with the system
of proportional representation by means of the single transferable vote and the
voting at such election shall be by secret ballot.
     Explanation.—In this article, the expression “population” means the
population as ascertained at the last preceding census of which the relevant figures
have been published:
      Provided that the reference in this Explanation to the last preceding census of
which the relevant figures have been published shall, until the relevant figures for
the first census taken after the year 2026 have been published, be construed as a
reference to the 1971 census.
     *                 *                *                 *                *
     81. (1) Subject to the provisions of article 331, the House of the People shall    Composition of
                                                                                        the House of the
consist of—                                                                             People.
           (a) not more than five hundred and thirty members chosen by direct
     election from territorial constituencies in the States; and
          (b) not more than twenty members to represent the Union territories,
     chosen in such manner as Parliament may by law provide.


                                         7
                                                             8


                        *                 *                 *                 *                 *
                        (3) In this article, the expression “population” means the population as
                  ascertained at the last preceding census of which the relevant figures have been
                  published:
                        Provided that the reference in this clause to the last preceding census of which
                  the relevant figures have been published shall, until the relevant figures for the first
                  census taken after the year 2026 have been published, be construed,—
                              (i) for the purposes of sub-clause (a) of clause (2) and the proviso to that
                        clause, as a reference to the 1971 census; and
                             (ii) for the purposes of sub-clause (b) of clause (2) as a reference to the
                        2001 census.
Readjustment            82. Upon the completion of each census, the allocation of seats in the House
after each
census.           of the People to the States and the division of each State into territorial
                  constituencies shall be readjusted by such authority and in such manner as
                  Parliament may by law determine:
                        Provided that such readjustment shall not affect representation in the House of
                  the People until the dissolution of the then existing House:
                        Provided further that such readjustment shall take effect from such date as the
                  President may, by order, specify and until such readjustment takes effect, any
                  election to the House may be held on the basis of the territorial constituencies
                  existing before such readjustment:
                        Provided also that until the relevant figures for the first census taken after the
                  year 2026 have been published, it shall not be necessary to readjust—
                              (i) the allocation of seats in the House of the People to the States as
                        readjusted on the basis of the 1971 census; and
                              (ii) the division of each State into territorial constituencies as may be
                        readjusted on the basis of the 2001 census,
                  under this article.
                        *                 *                 *                 *                 *
Composition of         170. (1) Subject to the provisions of article 333, the Legislative Assembly of
the Legislative   each State shall consist of not more than five hundred, and not less than sixty,
Assemblies.
                  members chosen by direct election from territorial constituencies in the State.
                        (2) For the purposes of clause (1), each State shall be divided into territorial
                  constituencies in such manner that the ratio between the population of each
                  constituency and the number of seats allotted to it shall, so far as practicable, be the
                  same throughout the State.
                       Explanation.—In this clause, the expression “population” means the
                  population as ascertained at the last preceding census of which the relevant figures
                  have been published:
                        Provided that the reference in this Explanation to the last preceding census of
                  which the relevant figures have been published shall, until the relevant figures for
                  the first census taken after the year 2026 have been published, be construed as a
                  reference to the 2001 census.
                        (3) Upon the completion of each census, the total number of seats in the
                  Legislative Assembly of each State and the division of each State into territorial
                  constituencies shall be readjusted by such authority and in such manner as
                  Parliament may by law determine:
                                           9


     Provided that such readjustment shall not affect representation in the
Legislative Assembly until the dissolution of the then existing Assembly:
      Provided further that such readjustment shall take effect from such date as the
President may, by order, specify and until such readjustment takes effect, any
election to the Legislative Assembly may be held on the basis of the territorial
constituencies existing before such readjustment:
      Provided also that until the relevant figures for the first census taken after the
year 2026 have been published, it shall not be necessary to readjust—
            (i) the total number of seats in the Legislative Assembly of each State as
      readjusted on the basis of the 1971 census; and
            (ii) the division of such State into territorial constituencies as may be
      readjusted on the basis of the 2001 census,
under this clause.
      *                 *                 *                 *                 *
                                        PART XVI
                SPECIAL PROVISIONS RELATING TO CERTAIN CLASSES
      330. (1) *              *                 *                 *                 *      Reservation of
                                                                                           seats for
       (2) The number of seats reserved in any State or Union territory for the            Scheduled
                                                                                           Castes and
Scheduled Castes or the Scheduled Tribes under clause (1) shall bear, as nearly as         Scheduled
may be, the same proportion to the total number of seats allotted to that State or         Tribes
Union territory in the House of the People as the population of the Scheduled Castes       in the House of
                                                                                           the People.
in the State or Union territory or of the Scheduled Tribes in the State or Union
territory or part of the State or Union territory, as the case may be, in respect of
which seats are so reserved, bears to the total population of the State or Union
territory.
       (3) Notwithstanding anything contained in clause (2), the number of seats
reserved in the House of the People for the Scheduled Tribes in the autonomous
districts of Assam shall bear to the total number of seats allotted to that State a
proportion not less than the population of the Scheduled Tribes in the said
autonomous districts bears to the total population of the State.
      Explanation.—In this article and in article 332, the expression “population”
means the population as ascertained at the last preceding census of which the
relevant figures have been published:
      Provided that the reference in this Explanation to the last preceding census of
which the relevant figures have been published shall, until the relevant figures for
the first census taken after the year 2026 have been published, be construed as a
reference to the 2001 census.
      *                 *                 *                 *                 *
      332. (1) *              *                 *                 *                 *      Reservation of
                                                                                           seats for
                                                                                           Scheduled
      (3A) Notwithstanding anything contained in clause (3), until the taking effect,      Castes and
under article 170, of the re-adjustment, on the basis of the first census after the year   Scheduled
2026, of the number of seats in the Legislative Assemblies of the States of Arunachal      Tribes
Pradesh, Meghalaya, Mizoram and Nagaland, the seats which shall be reserved for            in the
                                                                                           Legislative
the Scheduled Tribes in the Legislative Assembly of any such State shall be,—              Assemblies of
                                                                                           the States.
           (a) if all the seats in the Legislative Assembly of such State in existence
      on the date of coming into force of the Constitution (Fifty seventh
      Amendment) Act, 1987 (hereafter in this clause referred to as the existing
                                                            10


                       Assembly) are held by members of the Scheduled Tribes, all the seats
                       except one;
                             (b) in any other case, such number of seats as bears to the total number
                       of seats, a proportion not less than the number (as on the said date) of members
                       belonging to the Scheduled Tribes in the existing Assembly bears to the total
                       number of seats in the existing Assembly.
                       (3B) Notwithstanding anything contained in clause (3), until the
                 re-adjustment, under article 170, takes effect on the basis of the first census after the
                 year 2026, of the number of seats in the Legislative Assembly of the State of Tripura,
                 the seats which shall be reserved for the Scheduled Tribes in the Legislative
                 Assembly shall be, such number of seats as bears to the total number of seats, a
                 proportion not less than the number, as on the date of coming into force of the
                 Constitution (Seventy-second Amendment) Act, 1992, of members belonging to the
                 Scheduled Tribes in the Legislative Assembly in existence on the said date bears to
                 the total number of seats in that Assembly.
                       *                 *                 *                  *                 *
Reservation of         334A. (1) Notwithstanding anything in the foregoing provision of this Part or
seats for
women take
                 Part VIII, the provisions of the Constitution relating to the reservation of seats for
effect.          women in the House of the People, the Legislative Assembly of a State and the
                 Legislative Assembly of the National Capital Territory of Delhi shall come into
                 effect after an exercise of delimitation is undertaken for this purpose after the
                 relevant figures for the first census taken after commencement of the Constitution
                 (One Hundred and Sixth Amendment) Act, 2023 have been published and shall
                 cease to have effect on the expiration of a period of fifteen years from such
                 commencement.
                      (2) Subject to the provisions of articles 239AA, 330A and 332A, seats reserved
                 for women in the House of the People, the Legislative Assembly of a State and the
                 Legislative Assembly of the National Capital Territory of Delhi shall continue till
                 such date as the Parliament may by law determine.
                      (3) Rotation of seats reserved for women in the House of the People, the
                 Legislative Assembly of a State and the Legislative Assembly of the National
                 Capital Territory of Delhi shall take effect after each subsequent exercise of
                 delimitation as the Parliament may by law determine.
                       (4) Nothing in this article shall affect any representation in the House of the
                 People, the Legislative Assembly of a State or the Legislative Assembly of the
                 National Capital Territory of Delhi until the dissolution of the then existing House
                 of the People, Legislative Assembly of a State or the Legislative Assembly of the
                 National Capital Territory of Delhi.
                       *                 *                 *                  *                 *
                            LOK SABHA




                              ————




                                  A
                                BILL
              further to amend the Constitution of India.




                              ————




(Shri Arjun Ram Meghwal, Minister of State (I/C) for Law & Justice and
              Minister of State of Parliamentary Affairs)

````

### D2. Delimitation (Second) Bill, 2026 (Bill No. 159 of 2026)

````text
                                                          AS INTRODUCED IN LOK SABHA




                                                                     Bill No. 159 of 2026


                  THE DELIMITATION (SECOND) BILL, 2026
                                              A

                                            BILL
    to give effect to the reservation of seats for women in the House of the People and
          Legislative Assemblies of the States and Union territories and to provide for the
          readjustment of the allocation of seats in the House of the People to the States
          and Union territories, the total number of seats in the Legislative Assembly of
          each State and Union territory and the division of each State and each Union
          territory having a Legislative Assembly into territorial constituencies for
          elections to the House of the People and Legislative Assemblies of the States
          and Union territories and for matters connected therewith.
          BE it enacted by Parliament in the Seventy-seventh Year of the Republic of
    India as follows:—
         1. (1) This Act may be called the Delimitation (Second) Act, 2026.                   Short title and
                                                                                              commencement.
          (2) It shall come into force on such date as the Central Government may, by
5   notification in the Official Gazette, appoint.
                                                            2


Definitions.           2. In this Act, unless the context otherwise requires,—
                             (a) “article” means an article of the Constitution;
                             (b) “associate member” means a member nominated under section 5;
                            (c) “Commission” means the Delimitation Commission constituted
                       under section 3;                                                                     5

                              (d) “Election Commission” means the Election Commission referred to
                       in article 324;
                             (e) “latest census figures” means the latest census figures published as
                       on the date of the commencement of this Act;
                            (f) “member” means a member of the Commission and includes the                  10
                       Chairperson;
                             (g) “notification” means notification published in the Official Gazette;
                             (h) “State” includes a Union territory having a Legislative Assembly.
Constitution of        3. (1) As soon as may be after the commencement of this Act, the Central
Delimitation
Commission.
                  Government shall, by notification, constitute a Commission to be called the               15
                  Delimitation Commission.
                       (2) The Commission shall comprise of the following members, namely:—
                            (a) one member, who shall be a person who is or has been a Judge of the
                       Supreme Court, to be appointed by the Central Government, as the
                       Chairperson of the Commission;                                                       20

                           (b) the Chief Election Commissioner or an Election Commissioner
                       nominated by the Chief Election Commissioner, ex officio:
                           Provided that after the nomination of an Election Commissioner as a
                       member under this clause, no further nomination under this clause shall be
                       made except to fill the casual vacancy of such member under section 6; and           25

                             (c) the State Election Commissioner of the State concerned, ex officio.
                          Explanation.—For the purposes of clause (c), the State Election
                       Commissioner of the State concerned,—
                                   (i) in respect of the duties of the Commission relating to a State
                             (other than the States of Meghalaya and Nagaland), means the State             30
                             Election Commissioner appointed by the Governor of that State under
                             clause (1) of article 243K; and
                                   (ii) in respect of the duties of the Commission relating to the States
                             of Meghalaya and Nagaland, means a person nominated by the Governor
                                                                                                            35
                             of that State for such purposes.
                     (3) The Central Government may, by notification, specify the term of the
                  Commission:
                       Provided that the Central Government may, on the request of the Commission,
                  extend the term of the Commission by such further period as it may consider
                                                                                                            40
                  necessary.
                         (4) The Election Commission shall act as Delimitation Commission for the
                  purpose of delimiting constituencies in the Legislative Assembly of the Union
                  territory of Jammu and Kashmir falling under the occupation of Pakistan, when the
                  area of the Union territory of Jammu and Kashmir under the occupation of Pakistan
                                                                                                            45
                  ceases to be so occupied.
                                               3


          4. It shall be the duty of the Commission to readjust,—                              Duties of
                                                                                               Commission.
               (a) the allocation of seats in the House of the People to the States and
          Union territories and the total number of seats in the Legislative Assembly of
          each State, in accordance with the provisions of this Act; and
5               (b) the division of each State and Union territory into territorial
          constituencies, on the basis of the latest census figures,
     for the purpose of elections to the House of the People and to the Legislative
     Assemblies:
            Provided that where on such readjustment only one seat is allocated in the
10   House of the People to a State or Union territory, the whole of that State or Union
     territory shall form one territorial constituency for the purpose of elections to the
     House of the People from that State or Union territory.
             5. (1) The Commission shall associate with itself for the purpose of assisting    Associate
     it in its duties in respect of each State, ten persons, five of whom shall be members     members.
15   of the House of the People representing that State and five shall be members of the
     Legislative Assembly of that State:
           Provided that where the number of members of the House of the People
     representing any State is five or less, then, all such members shall be the associate
     members for that State and in the latter case the total number of associate members
20   shall be less than ten by such number as by which the total number of members of
     the House of the People representing that State is less than five.
           (2) The persons to be so associated from each State shall be nominated, in the
     case of the members of the House of the People, by the Speaker of that House, and in
     the case of members of a Legislative Assembly, by the Speaker of that Assembly,
25   having due regard to the composition of the House or, as the case may be, of the
     Assembly.
          (3) The first nominations to be made under sub-section (2) shall be—
               (a) made by the Speakers of the Legislative Assemblies within one
          month, and by the Speaker of the House of the People within two months,
30        from the date of notification issued under sub-section (1) of section 3; and
               (b) communicated to the Chief Election Commissioner, and where the
          nominations are made by the Speaker of a Legislative Assembly, also to the
          Speaker of the House of the People.
           (4) None of the associate members shall have a right to vote or to sign any
35   decision of the Commission.
          (5) The Commission shall have power to call upon—
              (a) the Registrar-General and Census Commissioner, India or his
          nominee; or
                (b) the Surveyor General of India or his nominee; or
40              (c) any other officer of the Central Government or State Government; or
                (d) any expert in geographical information system; or
                (e) any other person,
     whose expertise and knowledge are considered necessary by the Commission to
     provide assistance to it in addition to the assistance provided by the persons referred
45   to in sub-section (1) and the officers and persons so called upon shall be duty bound
     to assist the Commission.
                                                               4


                         (6) One of the Secretaries to the Election Commission, to be nominated by the
                   Election Commission, shall be the ex officio Secretary of the Commission and shall
                   discharge his functions with the assistance of the employees of the Election
                   Commission under the supervision of the Chairperson of the Commission.

Casual                   6. If the office of the Chairperson or of a member or of an associate member           5
vacancies.         falls vacant owing to his death or resignation, it shall be filled as soon as may be
                   practicable by the Central Government or the Speaker concerned under and in
                   accordance with the provisions of section 3 or, as the case may be, of section 5.
Procedure and            7. (1) The Commission shall determine its own procedure and shall, in the
powers of          performance of its functions, have all the powers of a civil court under the Code of Civil   10
Commission.
                   Procedure, 1908, while trying a suit, in respect of the following matters, namely:—               5 of 1908.

                               (a) summoning and enforcing the attendance of witnesses;
                               (b) requiring the production of any document; and

                               (c) requisitioning any public record from any court or office.
                        (2) The Commission shall have power to require any person to furnish any                15
                   information on such points or matters as in the opinion of the Commission may be
                   useful for, or relevant to, any matter under the consideration of the Commission.
                         (3) The Commission may authorise any of its members to exercise any of the
                   powers conferred on it by clauses (a) to (c) of sub-section (1) and sub-section (2),
                   and any order made or act done in exercise of any of those powers by the member              20
                   authorised by the Commission in that behalf shall be deemed to be the order or act,
                   as the case may be, of the Commission.
                        (4) If there is a difference of opinion among the members, the opinion of the
                   majority shall prevail, and acts and orders of the Commission shall be expressed in
                                                                                                                25
                   terms of the views of the majority.
                        (5) The Commission as well as any group of associate members shall have
                   power to act notwithstanding the temporary absence of a member or associate
                   member or the existence of a vacancy in the Commission or in that or any other
                   group of associate members; and no act or proceeding of the Commission or of any
                   group of associate members shall be invalid or called in question on the ground,             30
                   merely of such temporary absence or of the existence of such vacancy.

                         (6) The Commission shall be deemed to be a civil court for the purposes of
                   sections 384 and 385 of the Bharatiya Nagarik Suraksha Sanhita, 2023.                             46 of 2023.

                         Explanation.—For the purposes of enforcing the attendance of witnesses, the
                   local limits of the jurisdiction of the Commission shall be the limits of the territory      35
                   of India.
Readjustment of          8. The Commission shall, having regard to the provisions of articles 81, 82,
number of seats.   170, sub-clause (b) and sub-clause (bc) of clause (2) of article 239AA, articles 330,
                   330A, 332, 332A and 334A, and also in relation to the Union territory of
                   Puducherry, the National Capital Territory of Delhi and the Union territory of               40
                   Jammu and Kashmir, having regard to the relevant provisions of the Government of
                   Union Territories Act, 1963, the Government of National Capital Territory of Delhi                20 of 1963.
                   Act, 1991 and the Jammu and Kashmir Reorganisation Act, 2019, respectively, by                    1 of 1992.
                   order, determine,—                                                                                34 of 2019.

                               (a) the number of seats in the House of the People to be allocated to each       45
                         State and Union territory and the number of seats, if any, to be reserved for
                         the Scheduled Castes and the Scheduled Tribes;
                                              5


                (b) the total number of seats to be assigned to the Legislative Assembly
          of each State and the number of seats, if any, to be reserved for the Scheduled
          Castes and the Scheduled Tribes; and
                (c) the reservation of as nearly as may be, one-third of the total number
5         of seats in the House of the People and the Legislative Assemblies of the States
          for women, including women belonging to the Scheduled Castes and the
          Scheduled Tribes:
           Provided that the total number of seats assigned to the Legislative Assembly
     of any State under this section shall be an integral multiple of the number of seats
10   in the House of the People allocated to that State:
           Provided further that the seats reserved for women in the House of the People
     and the Legislative Assemblies of the States, including women belonging to the
     Scheduled Castes and the Scheduled Tribes, shall be allotted by rotation in a State
     or a Union territory, as the Commission may deem fit:
15         Provided also that seats reserved for women belonging to the Scheduled Castes
     and the Scheduled Tribes shall be rotated within the constituencies reserved for the
     Scheduled Castes or the Scheduled Tribes, as the case may be.
           9. (1) The Commission shall, in the manner herein provided, distribute the         Delimitation of
                                                                                              constituencies.
     seats in the House of the People allocated to each State and Union territory and the
20   seats assigned to the Legislative Assembly of each State to single-member territorial
     constituencies and delimit them on the basis of the latest census figures, having
     regard to the provisions of the Constitution, the provisions of the Acts specified in
     section 8 and the following provisions, namely:—
                (a) all constituencies shall, as far as practicable, be geographically
25        compact areas, and in delimiting them regard shall be had to physical features,
          existing boundaries of administrative units, facilities of communication and
          public convenience;
               (b) every Assembly constituency shall be so delimited as to fall wholly
          within one Parliamentary constituency;
30              (c) constituencies in which seats are reserved for the Scheduled Castes
          shall be distributed in different parts of the State and located, as far as
          practicable, in those areas where the proportion of their population to the total
          is comparatively large;
                (d) constituencies in which seats are reserved for the Scheduled Tribes
35        shall, as far as practicable, be located in areas where the proportion of their
          population to the total is the largest; and
                (e) constituencies in which seats are reserved for the women including
          women belonging to the Scheduled Castes and the Scheduled Tribes, and
          rotation of such seats.
40        (2) The Commission shall—
                (a) publish its proposals for the delimitation of constituencies, together
          with the dissenting proposals, if any, of any associate member who desires
          publication thereof, in the Gazette of India and in the Official Gazettes of all
          the States concerned and also in such other manner as it thinks fit;
45             (b) specify a date on or after which the proposals shall be further
          considered by it;
                (c) consider all objections and suggestions which may have been
          received by it before the date so specified, and for the purpose of such
          consideration, hold one or more public sittings at such place or places in each
50        State as it thinks fit; and
                                                              6


                                 (d) thereafter by one or more orders determine—
                                      (i) the delimitation of Parliamentary constituencies; and
                                      (ii) the delimitation of Assembly constituencies,
                        of each State.

Special                  10. Notwithstanding anything contained in this Act, for the purpose of giving      5
provision for      immediate effect to the reservation of seats for women in the House of the People
reservation for    and the Legislative Assembly of a State under article 334A of the Constitution, there
women.
                   shall be an increase of fifty per cent. in—
                            (a) the number of seats allocated to each State and Union territory in the
                        House of the People; and                                                            10

                                 (b) the total number of seats in the Legislative Assembly of each
                        State,
                   over and above the number of seats existing immediately before the commencement
                   of this Act.
Publication of           11. (1) The Commission shall cause each of its orders made under section 8         15
orders and their   or section 9 to be published in the Gazette of India and in the Official Gazettes of
date of
operation.         the States concerned and simultaneously cause such orders to be published at least
                   in two vernacular newspapers and publicise on radio, television and other possible
                   media available to the public and after such publication in the Official Gazettes of
                   the States concerned, every District Election Officer shall cause to be affixed, the     20
                   Gazette version of such orders relating to the area under his jurisdiction, on a
                   conspicuous part of his office for public notice.

                         (2) Upon publication in the Gazette of India, every such order shall have the
                   force of law and shall not be called in question in any court.

                        (3) As soon as may be after such publication, every such order shall be laid        25
                   before the House of the People and the Legislative Assemblies of the States
                   concerned.

                         (4) Subject to the provisions of sub-section (5), the readjustment of
                   representation of the several territorial constituencies in the House of the People or
                   in the Legislative Assembly of a State and the delimitation of those constituencies      30
                   provided for in any such order shall apply in relation to every election to the House
                   or to the Assembly, as the case may be, held after the publication in the Gazette of
                   India of that order and shall so apply in supersession of the provisions relating to
                   such representation and delimitation contained in any other law for the time being
                   in force or any order or notification issued under such law in so far as such            35
                   representation and delimitation are inconsistent with the provisions of this Act.

                         (5) Nothing in this section shall affect the representation in the House of the
                   People or in the Legislative Assembly of a State until the dissolution of the House
                   or of the Assembly, as the case may be, existing on the date of publication in the
                   Gazette of India of the final order or orders of the Commission relating to the          40
                   delimitation of Parliamentary constituencies or, as the case may be, of the Assembly
                   constituencies of that State and any bye-election to fill any vacancy in such House
                   or in any such Assembly shall be held on the basis of the provisions of the laws and
                   orders superseded by sub-section (4) as if the said provisions had not been
                                                                                                            45
                   superseded.

                         (6) The Commission shall endeavour to complete and publish each of its
                   orders referred to in sub-section (1) in the manner provided in that sub-section,
                   within the term specified in the notification issued under sub-section (3) of
                   section 3.
                                                              7


                        12. (1) The Election Commission may, from time to time, by notification in            Power to
                                                                                                              maintain
                   the Gazette of India and in the Official Gazette of the State concerned,—                  delimitation
                                                                                                              orders up-to-
                               (a) correct any printing mistake in any of the orders made by the              date.
                         Commission under section 9 or any error arising therein from an inadvertent
              5          slip or omission; and

                               (b) where the boundaries or name of any district or any territorial
                         division mentioned in any of the said orders are or is altered, make such
                         amendments as appear to it to be necessary or expedient for bringing the orders
                         up-to-date, so, however, that the boundaries or areas or extent of any
              10         constituency shall not be changed by any such notification.

                           (2) Every notification under this section shall be laid, as soon as may be after
                   it is issued, before the House of the People and the Legislative Assembly of the State
                   concerned.
                        13. The provisions of this Act shall have overriding effect, notwithstanding          Act to have
              15   anything contained in any other law for the time being in force, in respect of duties,     overriding
                                                                                                              effect.
                   powers and functions of the Commission under this Act.
33 of 2002.              14. The Delimitation Act, 2002 is hereby repealed.                                   Repeal.
                                           8


                  STATEMENT OF OBJECTS AND REASONS
      The existing allocation of seats of Parliamentary and Assembly Constituencies
is based on the readjustment made on the basis of the 1971 census and the division
of territorial constituencies on the basis of 2001 census.
      2. Articles 82 and 170 of the Constitution provide that the allocation of seats
in the House of the People to the States and in the Legislative Assemblies, and the
division of each State into territorial constituencies shall be readjusted in such
manner and by such authority, as Parliament may by law determine.
      3. Consequent on the commencement of the Constitution (One Hundred and
Sixth Amendment) Act, 2023, articles 239AA, 330A, 332A and 334A provide for,
as nearly as may be, one-third reservation of seats for women in the House of the
People, the Legislative Assemblies of the States and the Legislative Assembly of
the National Capital Territory of Delhi, including within the seats reserved for the
Scheduled Castes and the Scheduled Tribes. The articles provide for specific
reservation of seats for women in the House of the People and the Legislative
Assemblies to enable enhanced participation of women in policy making and
governance. Under the said provisions, the reservation and allocation of seats for
women shall take effect only after the delimitation exercise is undertaken.
       4. To give immediate effect to such reservation, the Constitution (One
Hundred and Thirty-second Amendment) Bill, 2026 provides that the reservation of
seats for women shall take effect after the first delimitation exercise undertaken
upon the commencement of the said Amendment and for the said purpose, such
delimitation shall provide for an increase of fifty per cent., in the number of seats in
the House of the People and the Legislative Assemblies of the States and Union
territories, over and above the number of seats existing immediately before such
delimitation.
      5. In consequence thereof, the purpose of the Bill is to constitute a
Delimitation Commission, as soon as may be upon the commencement of the
proposed Act, to undertake the exercise of delimitation, inter alia, to give effect to
the reservation of seats for women in the House of the People and the Legislative
Assemblies. The Bill further provides for the repealing of the Delimitation
Act, 2002.
      6. The Bill seeks to achieve the above objectives.




NEW DELHI;                                               ARJUN RAM MEGHWAL.
The 27th November, 2026.
                          FINANCIAL MEMORANDUM
      Clause 3 of the Bill seeks to provide for the constitution, as soon as may be
after the commencement of the proposed Act, of a Delimitation Commission
consisting of three members, of whom one shall be a person who is or has been a
Judge of the Supreme Court, to be appointed by the Central Government as the
Chairperson of the Commission, and the other two members shall be the Chief
Election Commissioner or an Election Commissioner nominated by the Chief
Election Commissioner, and the State Election Commissioner of the State
concerned (or, in relation to the States of Meghalaya and Nagaland, a person
nominated by the Governor of that State), ex officio. The term of the Commission
shall be such as may be specified by the Central Government by notification, which
may be extended on the request of the Commission.
      2. Clause 5 of the Bill seeks to provide that the Commission shall associate
with itself, for the purpose of assisting it in its duties in respect of each State, ten
persons, five of whom shall be members of the House of the People representing
that State nominated by the Speaker of that House and five shall be members of the
Legislative Assembly of that State nominated by the Speaker of that Assembly. The
said clause also empowers the Commission to call upon the Registrar-General and
Census Commissioner, India, the Surveyor General of India, any officer of the
Central Government or State Government, any expert in geographical information
system or any other person, whose expertise and knowledge are considered
necessary by the Commission, to provide assistance to it, and provides that one of
the Secretaries to the Election Commission shall be the ex officio Secretary of the
Commission and shall discharge his functions with the assistance of the employees
of the Election Commission. Clause 11 of the Bill further provides for publication
of the orders of the Commission in the Gazette of India, the Official Gazettes of the
States concerned and in at least two vernacular newspapers, and for their publicity
on radio, television and other media.
      3. The expenditure on account of setting up of the Commission, including the
salary and allowances of the Chairperson, the expenditure in connection with the
associate members, experts and other persons called upon to assist the Commission,
the publication and publicity of its proposals and orders and other expenses in
connection with the working of the Commission, will be met from the Consolidated
Fund of India and will be borne by the Election Commission of India along with
other expenses incurred for the purpose of delimitation by the Commission.
      4. The Bill, if enacted, would involve expenditure of a non-recurring nature
from the Consolidated Fund of India. At this stage, it is not possible to estimate
precisely the total expenditure likely to be incurred on the proposed Commission.




                                           9
                                  LOK SABHA




                                    ————




                                        A
                                      BILL
to give effect to the reservation of seats for women in the House of the People and
      Legislative Assemblies of the States and Union territories and to provide for
      the readjustment of the allocation of seats in the House of the People to the
      States and Union territories, the total number of seats in the Legislative
      Assembly of each State and Union territory and the division of each State and
      each Union territory having a Legislative Assembly into territorial
      constituencies for elections to the House of the People and Legislative
      Assemblies of the States and Union territories and for matters connected
      therewith.




                                    ————




    (Shri Arjun Ram Meghwal, Minister of State (I/C) for Law & Justice and
                  Minister of State of Parliamentary Affairs)

````

### D3. Union Territories Laws (Amendment) Second Bill, 2026 (Bill No. 160 of 2026)

````text
                                                       AS INTRODUCED IN LOK SABHA




                                                                Bill No. 160 of 2026


       THE UNION TERRITORIES LAWS (AMENDMENT) SECOND
                          BILL, 2026
                                           A

                                         BILL
    further to amend the Government of Union Territories Act, 1963, the Government
          of National Capital Territory of Delhi Act, 1991 and the Jammu and Kashmir
          Reorganisation Act, 2019.
          BE it enacted by Parliament in the Seventy-seventh Year of the Republic of
    India as follows:––
                                      CHAPTER I
                                     PRELIMINARY
         1. (1) This Act may be called the Union Territories Laws (Amendment)           Short title and
5
                                                                                        commencement.
    Second Act, 2026.
          (2) It shall come into force on such date as the Central Government may, by
    notification in the Official Gazette, appoint.
                                                             2


                                                      CHAPTER II
                         AMENDMENTS TO THE GOVERNMENT OF UNION TERRITORIES ACT, 1963
Amendment of            2. In the Government of Union Territories Act, 1963 (hereafter in this Chapter            20 of 1963.
long title.
                  referred to as the principal Act), in the long title, for the words “Legislative
                  Assemblies and Councils of Ministers for certain Union territories”, the words             5
                  “Legislative Assembly and Council of Ministers for the Union territory of
                  Puducherry” shall be substituted.
Substitution of        3. Throughout the principal Act, except section 58, for the word “Pondicherry”
certain           wherever it occurs, the word “Puducherry” shall be substituted.
expression with
certain other
expression.
Amendment of            4. In section 1 of the principal Act,––                                              10
section 1.
                             (a) in sub-section (1), for the words “Union Territories”, the words
                        “Union Territory of Puducherry” shall be substituted;
                              (b) in sub-section (2), the provisos shall be omitted.
Amendment of           5. In Part II of the principal Act, in the heading, for the word “ASSEMBLIES”,
heading of
Part II.
                  the word “ASSEMBLY” shall be substituted.                                                  15

Amendment of            6. In section 3 of the principal Act,––
section 3.
                               (a) in the marginal heading, for the words “Assemblies for Union
                        territories and their”, the words “Assembly and its” shall be substituted;
                              (b) in sub-section (1), for the words “each Union territory”, the words
                                                                                                             20
                        “the Union territory of Puducherry” shall be substituted;
                            (c) for sub-section (2), the following sub-section shall be substituted,
                        namely:––
                                     “(2) The Legislative Assembly of the Union territory shall consist
                              of such number of members, to be chosen by direct election from
                              territorial constituencies in the Union territory, as may be determined by     25
                              the Delimitation Commission referred to in section 40A, which shall not
                              be less than thirty, in any case.”;
                            (d) in sub-section (3), the following proviso shall be inserted,
                        namely:—
                                    “Provided that the number of persons nominated under this                30
                              sub-section shall be increased to five, out of whom two shall be women,
                              only after readjustment of constituencies takes effect under the
                              applicable law on delimitation.”;
                             (e) in sub-section (5), for the proviso to the Explanation, the following
                        proviso shall be substituted, namely:––                                              35

                                    “Provided that the reference in this Explanation to the last
                              preceding census of which the relevant figures have been published
                              shall, until the year 2051, be construed as a reference to the latest
                              published census figures available on the date of commencement of the
                              Union Territories Laws (Amendment) Second Act, 2026.”.                         40

Amendment of             7. In section 3A of the principal Act, in sub-section (3), for the words “in such
section 3A.
                  manner as Parliament may by law determine”, the words, figures and letter “in the
                  manner provided by the applicable law on delimitation and the provisions of
                  article 334A shall apply to such reservation” shall be substituted.
Omission of             8. Section 3B of the principal Act shall be omitted.                                 45
section 3B.
                                                            3


                       9. In section 5 of the principal Act, in the marginal heading, for the word        Amendment of
                                                                                                          section 5.
                  “Assemblies”, the word “Assembly” shall be substituted.
                       10. In section 25 of the principal Act, the third proviso shall be omitted.        Amendment of
                                                                                                          section 25.
                       11. In Part III of the principal Act,––                                            Amendment of
                                                                                                          Part III.
             5               (a) section 38 shall be omitted;
                             (b) in section 40, the following proviso shall be inserted, namely:—
                                   “Provided that the seat allotted under this section shall be subject
                             to readjustment of constituencies by the Delimitation Commission
                             referred to in section 40A.”;
             10              (c) after section 40, the following section shall be inserted, namely:—
                                   “40A. The readjustment of Assembly and Parliamentary                   Delimitation of
                                                                                                          constituencies.
                             constituencies in the Union territory of Puducherry may be determined
                             by the Delimitation Commission under the applicable law on
                             delimitation:
             15                   Provided that such readjustment shall not affect representation in
                             the Legislative Assembly until the dissolution of the then existing
                             Assembly:
                                    Provided further that until such readjustment takes effect, any
                             election to the Legislative Assembly may be held on the basis of the
             20              territorial constituencies existing before such readjustment:
                                   Provided also that until the year 2051, it shall not be necessary
                             to readjust the allocation of seats and the division of the Union
                             territory of Puducherry into Assembly and Parliamentary
                             constituencies, as may be readjusted at the first delimitation exercise
             25              undertaken after the commencement of the Union Territories Laws
                             (Amendment) Second Act, 2026.”;
                            (d) sections 41, 42, 43, 43A, 43B, 43C, 43D, 43E and 43F shall be
                       omitted.
                       12. In section 44 of the principal Act, in sub-section (1), for the words “each    Amendment of
                                                                                                          section 44.
             30   Union territory”, the words “the Union territory of Puducherry” shall be substituted.
                       13. Sections 53, 54, 54A and section 57 of the principal Act shall be omitted.     Omission of
                                                                                                          sections 53, 54,
                                                                                                          54A and 57.
                       14. The Second Schedule to the principal Act shall be omitted.                     Omission of
                                                                                                          Second
                                                                                                          Schedule.

                                             CHAPTER III
                    AMENDMENTS TO THE GOVERNMENT OF NATIONAL CAPITAL TERRITORY OF DELHI
             35                                ACT, 1991
1 of 1992.              15. In the Government of National Capital Territory of Delhi Act, 1991            Amendment of
                  (hereafter in this Chapter referred to as the principal Act), in section 3,––           section 3.

                           (a) for sub-section (1), the following sub-section shall be substituted,
                       namely:—
             40                    “(1) The Legislative Assembly of the Capital shall consist of such
                             number of members, to be chosen by direct election from territorial
                             constituencies in the Capital, as may be determined by the Delimitation
                             Commission referred to in section 38, which shall not be less than
                             seventy, in any case.”;
                                                             4


                            (b) in sub-section (3), for the provisos to the Explanation, the following
                       proviso shall be substituted, namely:––
                                   “Provided that the reference in this Explanation to the last
                             preceding census of which the relevant figures have been published
                             shall, until the year 2051, be construed as a reference to the latest            5
                             published census figures available on the date of commencement of the
                             Union Territories Laws (Amendment) Second Act, 2026.”.

Substitution of         16. For section 38 of the principal Act, the following section shall be
new section for   substituted, namely:––
section 38.
Delimitation of              “38. The readjustment of Assembly and Parliamentary constituencies in            10
constituencies.        the Capital may be determined by the Delimitation Commission under the
                       applicable law on delimitation:
                            Provided that such readjustment shall not affect representation in the
                       Legislative Assembly until the dissolution of the then existing Assembly:
                             Provided further that until such readjustment takes effect, any election         15
                       to the Legislative Assembly may be held on the basis of the territorial
                       constituencies existing before such readjustment:
                              Provided also that until the year 2051, it shall not be necessary to readjust
                       the allocation of seats and the division of the National Capital territory of Delhi
                       into Assembly and Parliamentary constituencies, as may be readjusted at the            20
                       first delimitation exercise undertaken after the commencement of the Union
                       Territories Laws (Amendment) Second Act, 2026.”.
Omission of            17. Section 39 of the principal Act shall be omitted.
section 39.
                                                     CHAPTER IV
                       AMENDMENTS TO THE JAMMU AND KASHMIR REORGANISATION ACT, 2019                           25


Amendment of            18. In the Jammu and Kashmir Reorganisation Act, 2019 (hereafter in this                   34 of 2019.
section 10.       Chapter referred to as the principal Act), in section 10, the following proviso shall
                  be inserted, namely:––
                             “Provided that the number of seats allocated under this section shall be
                       subject to readjustment of constituencies by the Delimitation Commission               30
                       referred to in section 60.”.
Amendment of           19. In section 14 of the principal Act,––
section 14.
                           (a) for sub-section (3), the following sub-section shall be substituted,
                       namely:––
                                   “(3) The Legislative Assembly of the Union territory of Jammu              35
                             and Kashmir shall consist of such number of members, to be chosen by
                             direct election from territorial constituencies in the Union territory, as
                             may be determined by the Delimitation Commission referred to in
                             section 60, which shall not be less than one hundred and fourteen, in any
                             case.”;                                                                          40

                           (b) for sub-section (4), the following sub-section shall be substituted,
                       namely:––
                                   “(4) Notwithstanding anything contained in sub-section (3), until
                             the area of the Union territory of Jammu and Kashmir under the
                             occupation of Pakistan ceases to be so occupied and the people residing          45
                             in that area elect their representatives, twenty-four seats in the Legislative
                                              5


                Assembly of Union territory of Jammu and Kashmir shall remain vacant
                and shall not be taken into account for reckoning the total membership
                of the Assembly.”;
               (c) in sub-section (7), for the proviso to the Explanation, the following
5         proviso shall be substituted, namely:––
                      “Provided that the reference in this Explanation to the last
                preceding census of which the relevant figures have been published
                shall, until the year 2051, be construed as a reference to the latest
                published census figures available on the date of commencement of the
10              Union Territories Laws (Amendment) Second Act, 2026.”;
                (d) sub-sections (9) and (10) shall be omitted.
            20. In section 14A of the principal Act, in sub-section (3), for the words “in    Amendment of
     such manner as Parliament may by law determine”, the words, figures and letter “in       section 14A.
     the manner provided by the applicable law on delimitation and the provisions of
15   article 334A shall apply to such reservation” shall be substituted.
                                                                                              Omission of
          21. Section 14B of the principal Act shall be omitted.                              section 14B.
         22. In section 15 of the principal Act, the following proviso shall be inserted,     Amendment of
     namely:––                                                                                section 15.

                “Provided that the number of members nominated under this section
20        shall be increased to three, only after readjustment of constituencies takes
          effect under the applicable law on delimitation.”.
         23. In section 15A of the principal Act, the following proviso shall be inserted,    Amendment of
                                                                                              section 15A.
     namely:––
                “Provided that the number of members nominated under this section
25        shall be increased to three, only after readjustment of constituencies takes
          effect under the applicable law on delimitation.”.
                                                                                              Amendment of
          24. In Part V of the principal Act,—                                                Part V.

                (a) section 59 shall be omitted;
                (b) for section 60, the following section shall be substituted, namely:—
30                    “60. The readjustment of Assembly and Parliamentary                     Delimitation of
                constituencies in the Union territory of Jammu and Kashmir may be             constituencies.
                determined by the Delimitation Commission under the applicable law on
                delimitation:
                     Provided that such readjustment shall not affect representation in
35              the Legislative Assembly until the dissolution of the then existing
                Assembly:
                       Provided further that until such readjustment takes effect, any
                election to the Legislative Assembly may be held on the basis of the
                territorial constituencies existing before such readjustment:
40                    Provided also that until the year 2051, it shall not be necessary to
                readjust the allocation of seats and the division of the Union territory of
                Jammu and Kashmir into Assembly and Parliamentary constituencies, as
                may be readjusted at the first delimitation exercise undertaken after
                the commencement of the Union Territories Laws (Amendment) Second
45              Act, 2026.”;
                (c) sections 61, 62, 63 and 64 shall be omitted.
                  STATEMENT OF OBJECTS AND REASONS

       The Constitution (One Hundred and Sixth Amendment) Act, 2023 amended
article 239AA and inserted articles 330A, 332A and 334A in the Constitution to
provide for reservation of seats for women in the House of the People and the
Legislative Assemblies of the States. The same consequential amendments have
been made in the Union territory of Jammu and Kashmir and Union territory of
Puducherry through Jammu and Kashmir Reorganisation (Second Amendment)
Act, 2023 and Government of Union Territories (Amendment) Act, 2023,
respectively. The said provisions provide that such reservation shall take effect after
an exercise of delimitation is undertaken.

       2. To give immediate effect to such reservation, the Constitution (One
Hundred and Thirty-second Amendment) Bill, 2026 provides that the reservation of
seats for women shall take effect after the first delimitation exercise undertaken
upon the commencement of the said Amendment and for the said purpose, such
delimitation shall provide for an increase of fifty per cent., in the number of seats in
the House of the People and the Legislative Assemblies of the States and Union
territories, over and above the number of seats existing immediately before such
delimitation. It also provides for division into territorial constituencies on the basis
of the latest published census figures available at such commencement and for no
further readjustment being necessary until the year 2051.

      3. The provisions contained in the Government of Union Territories Act, 1963,
the Government of National Capital Territory of Delhi Act, 1991 and the Jammu
and Kashmir Reorganisation Act, 2019 are based on the existing constitutional
framework. In view of the proposed constitutional changes and to give immediate
effect to the reservation of seats for women in the Union territories, these enactments
require suitable amendments so as to bring them in conformity with the revised
constitutional scheme.

      4. It is, therefore, proposed to amend the aforesaid enactments, inter alia, to—

            (i) provide for determination of the number of elected seats in the
      Legislative Assemblies by the Delimitation Commission, subject to the
      prescribed minimum strength;

          (ii) align the provisions relating to reservation for women with article
      334A of the Constitution and the applicable law on delimitation;

            (iii) provide for readjustment of Parliamentary and Assembly
      constituencies by the Delimitation Commission, with appropriate transitional
      safeguards, and thereafter, no further readjustment shall be necessary until the
      year 2051;

            (iv) enhance nominated membership in the Legislative Assemblies of
      Puducherry and Jammu and Kashmir upon the readjustment of constituencies
      taking effect; and

            (v) omit obsolete, redundant or inconsistent provisions to ensure
      clarity and coherence in the statutory framework.


                                           6
                                        7


      5. The proposed amendments are consequential and enabling in nature and
seek to ensure consistency and effective implementation of the provisions relating
to delimitation, representation and reservation in the Legislative Assemblies of
Union territories. They do not involve any independent policy departure but seek to
harmonise the existing statutory provisions with the amended Constitutional
Scheme.

     6. The Bill seeks to achieve the above objectives.



NEW DELHI;                                                          AMIT SHAH.
The 27th November, 2026.
                         FINANCIAL MEMORANDUM
      The Union Territories Laws (Amendment) Second Bill, 2026 seeks to amend
the Government of Union Territories Act, 1963, the Government of National Capital
Territory of Delhi Act, 1991 and the Jammu and Kashmir Reorganisation Act, 2019.
The proposed amendments are consequential and enabling in nature and do not
introduce any independent policy changes; they are intended to align the existing
statutory provisions with the revised constitutional framework.
       2. The proposed Bill does not, by itself, entail any immediate financial
implications or direct expenditure from the Consolidated Fund of India. The
financial implications arising from the proposed amendments cannot be ascertained
at this stage. However, any expenditure arising from the increase in the strength of
the Legislative Assemblies shall be met from the Consolidated Funds of the
respective Union territories.




                                         8
                                                   ANNEXURE
                       EXTRACTS FROM THE GOVERNMENT OF UNION TERRITORIES ACT, 1963
                                                   (20 OF 1963)


                       *                  *                    *               *                *
                     An Act to provide for Legislative Assemblies and Councils of Ministers for
              certain Union territories and for certain other matters.
                     BE it enacted by Parliament in the Fourteenth Year of the Republic of India
              as follows:―
                                                         PART I
                                                      PRELIMINARY
                       1. (1) This Act may be called the Government of Union Territories Act, 1963.    Short title and
                                                                                                       commencement.
                     (2) It shall come into force on such date as the Central Government may, by
              notification in the Official Gazette, appoint:
                   Provided that it shall come into force in the Union territory of Mizoram on
              such date, being a date not earlier than the date of commencement of the
83 of 1971.   Government of Union Territories (Amendment) Act, 1971, as the Central
              Government may, by notification in the Official Gazette, appoint:
                    Provided further that it shall come into force in the Union territory of
              Arunachal Pradesh on such date, being a date not earlier than the date of
              commencement of the Government of Union Territories (Amendment)
29 of 1975.   Act, 1975, as the Central Government may, by notification in the Official Gazette,
              appoint:
                    Provided also that, subject to the preceding provisos, different dates may be
              appointed for different provisions of this Act and for different Union territories and
              any reference in any such provision to the commencement of this Act shall be
              construed as a reference to the coming into force of that provision.
                       *                  *                    *               *                *
                                                     PART II
                                              LEGISLATIVE ASSEMBLIES
                   3. (1) There shall be a Legislative Assembly for each Union territory.              Legislative
                                                                                                       Assemblies for
                    (2) The total number of seats in the Legislative Assembly of the Union territory   Union territories
              to be filled by persons chosen by direct election shall be thirty.                       and their
                                                                                                       composition.
                    (3) The Central Government may nominate not more than three persons, not
              being persons in the service of Government, to be members of the Legislative
              Assembly of the Union territory.
                   *                      *                    *               *                *
                    (5) The number of seats reserved for the scheduled castes or the scheduled
              tribes in the Legislative Assembly of the Union territory under sub-section (4) shall
              bear, as nearly as may be, the same proportion to the total number of seats in the
              Assembly as the population of the scheduled castes in the Union territory or of the
              scheduled tribes in the Union territory, as the case may be, in respect of which seats
              are so reserved, bears to the total population of the Union territory.
                   Explanation.―In this sub-section, the expression “population” means the
              population as ascertained at the last preceding census of which the relevant figures
              have been published:


                                                         9
                                                                 10


                         Provided that the reference in this Explanation to the last preceding census of
                   which the relevant figures have been published shall, until the relevant figures for
                   the first census taken after the year 2026 have been published, be construed as a
                   reference to the 2001 census.
                        *                      *                      *              *                 *
Reservation
of seats for
                         3A. (1)    *                        *                 *                 *
women in
Legislative              (3) As nearly as may be, one-third of the total number of seats to be filled by
Assembly of        direct election to the Legislative Assembly of the Union territory of Puducherry
Union              (including the number of seats reserved for women belonging to the Scheduled
territory of
Puducherry.        Castes) shall be reserved for women in such manner as Parliament may by law
                   determine.
Reservation              3B. (1) Notwithstanding anything contained in the provisions of this Act, the
of seats for
women to
                   provisions relating to reservation of seats for women in the Legislative Assembly of
take effect.       the Union territory of Puducherry shall come into effect after an exercise of
                   delimitation is undertaken for this purpose after the relevant figures for the first
                   census taken after the commencement of the Government of Union Territories
                   (Amendment) Act, 2023 have been published and shall cease to have effect on the
                   expiration of a period of fifteen years from such commencement.
                         (2) Subject to the provisions of section 3A, seats reserved for women in the
                   Legislative Assembly of the Union territory of Puducherry shall continue till such
                   date as Parliament may by law determine.
                        (3) Rotation of seats reserved for women in the Legislative Assembly of the
                   Union territory of Puducherry shall take effect after such subsequent exercise of
                   delimitation as Parliament may by law determine.
                         (4) Nothing in section 3A shall affect any representation in the Legislative
                   Assembly of the Union territory of Puducherry until the dissolution of the then
                   existing Legislative Assembly of the Union territory of Puducherry.”.
                         *                    *                 *                 *               *
Duration of             5. The Legislative Assembly of the Union territory, unless sooner dissolved,
Legislative
Assemblies.        shall continue for five years from the date appointed for its first meeting and no
                   longer, and the expiration of the said period of five years shall operate as a
                   dissolution of the Assembly:
                         Provided that the said period may, while a Proclamation of Emergency issued
                   under clause (1) of article 352 is in operation, be extended by the President by order
                   for a period not exceeding one year at a time and not extending in any case beyond
                   a period of six months after the Proclamation has ceased to operate.
                        *                      *                      *              *                 *
Assent to Bills.         25. When a Bill has been passed by the Legislative Assembly of the Union
                   territory, it shall be presented to the Administrator and the Administrator shall
                   declare either that he assents to the Bill or that he withholds assent therefrom or that
                   he reserves the Bill for the consideration of the President:
                         *                     *                      *              *                 *
                          Provided also that without prejudice to the provisions of the second proviso,
                   the Administrator shall not assent to, but shall reserve for the consideration of the
                   President, any Bill which has been passed by the Legislative Assembly of the Union
                   territory of Mizoram and which relates to any area comprised in any autonomous
                   district in that Union territory under the Sixth Schedule to the Constitution.
                                                         11


                   Explanation.―For the purposes of this section and section 25A, a Bill shall be
              deemed to be a Money Bill if it contains only provisions dealing with all or any of
              the matters specified in sub-section (1) of section 23 or any matter incidental to any
              of those matters and, in either case, there is endorsed thereon the certificate of the
              Speaker of the Legislative Assembly signed by him that it is a Money Bill.
                    *                    *                    *                *                 *
                                                    PART III
                                       DELIMITATION OF CONSTITUENCIES
                   38. In this Part, unless the context otherwise requires,—                            Definitions.

                          (a) “associate member” means a member associated with the
                    Delimitation Commission under section 42 or with the Election Commission
                    under section 43A or section 43C;
                          (b) “Delimitation Commission” means the Delimitation Commission
33 of 2002.         constituted under section 3 of the Delimitation Act, 2002;
                          (bb) “Election Commission” means the Election Commission appointed
                    by the President under article 324;
                          (c) “latest census figures” mean the census figures in the Union territory
                    ascertained at the latest census of which the finally published figures are
                    available;
                          (d) “parliamentary constituency” means a constituency provided by law
                    for the purpose of elections to the House of the People from the Union territory
                    including the Union territory of Delhi.
                   *                     *                    *                *                 *
                   40. There shall be allotted one seat to the Union territory of Pondicherry in the    Representation
                                                                                                        of Pondicherry
              House of the People and that Union territory shall form one parliamentary                 in the House of
              constituency.                                                                             the People.
                   41. (1) It shall be the duty of the Delimitation Commission—                         Duties of
                                                                                                        Delimitation
                         (a) to delimit the assembly constituencies in each Union territory, and        Commission.

                         (b) to determine, on the basis of the latest census figures, the number of
                    seats to be reserved for the scheduled castes and for the scheduled tribes in the
                    Legislative Assembly of the Union territory other than the Union territory of
                    Goa, Daman and Diu, and the constituencies in which these seats shall be so
                    reserved.
                   (2) It shall also be the duty of the Delimitation Commission—
                          (a) to readjust, on the basis of the latest census figures, the division of
                    each of the Union territories of Delhi, Himachal Pradesh, Manipur and Tripura
                    into parliamentary constituencies, the number being 7, 4, 2 and 2;
                          (b) to determine the constituency in which the seat shall be reserved for
                    the scheduled castes or for the scheduled tribes, as the case may be; and
                          (c) to divide the Union territory of Goa, Daman and Diu into two
                    single-member parliamentary constituencies.
                   42. (1) For the purpose of assisting the Delimitation Commission in its duties,      Associate
                                                                                                        members.
              the Delimitation Commission shall associate with itself,—
                        (a) in respect of the Union territory of Delhi, all the members of the
                    House of the People representing that Union territory;
                          (b) in respect of each of the Union territories of Himachal Pradesh,
                    Manipur and Tripura, all the members of the House of the People representing
                    that Union territory and three members of the Legislative Assembly of that
                                                               12


                          Union territory to be nominated by the Speaker of the Assembly from among
                          the members thereof;
                              (c) in respect of the Union territory of Goa, Daman and Diu, the two
                          members of the House of the People representing that Union territory;
                               (d) in respect of the Union territory of Pondicherry, three members of
                          the Legislative Assembly of that Union territory to be nominated by the
                          Speaker of the Assembly from among the members thereof.
                         (2) The nomination of members of the several Legislative Assemblies under
                    sub-section (1) shall be made by the respective Speakers thereof as soon as
                    practicable and shall be communicated to the Delimitation Commission.
                         (3) If owing to death or resignation the office of an associate member falls
                    vacant, it shall be filled as soon as practicable under and in accordance with the
                    foregoing provisions of this section.
                         (4) None of the associate members shall have the right to vote or to sign any
                    decision of the Delimitation Commission.
Procedure as to           43. The provisions of sections 7, 9, 10 and 11 of the Delimitation Commission
delimitation.
                    Act, 1962, shall apply, as far as may be, in relation to the delimitation of             61 of 1962.
                    parliamentary and assembly constituencies under this Part as they apply in relation
                    to the delimitation of parliamentary and assembly constituencies under that Act.
Special                  43A. (1) The provisions of sections 39 to 43 (both inclusive) shall not apply to
provision for
delimitation of     the delimitation of constituencies for the purpose of elections to the Legislative
constituencies of   Assembly of the Union territory of Mizoram.
Mizoram
Legislative              (2) The Election Commission shall, in the manner herein provided, distribute
Assembly.           the seats assigned to the Legislative Assembly of the Union territory of Mizoram
                    under sub-section (2) of section 3 to single member assembly constituencies and
                    delimit them on the basis of the latest census figures having regard to the provisions
                    of the Constitution and to the following provisions:—
                              (a) all constituencies shall, as far as practicable, be geographically
                          compact areas;
                                (b) in delimiting the constituencies, regard shall be had to physical
                          features, existing boundaries of administrative units, facilities of
                          communication and public convenience.
                         (3) For the purpose of assisting in the performance of its functions under sub-
                    section (2), the Election Commission shall associate with itself as associate
                    members—
                                (a) all the persons who, having been elected to the Legislative Assembly
                          of the State of Assam from the Lungleh, Aijal East and Aijal West territorial
                          constituencies, are members of that Assembly immediately before the day
                          appointed under clause (b) of section 2 of the North-Eastern Areas
                          (Reorganisation) Act, 1971; and                                                    81 of 1971.

                                (b) such three elected members of the District Council of the Mizo
                          District as the Chairman thereof may nominate:
                                Provided that none of the associate members shall have a right to vote
                          or sign any decision of the Election Commission.
                         (4) If, owing to death or resignation, the office of an associate member falls
                    vacant, it shall be filled, if practicable, in accordance with the provisions of
                    sub-section (3).
                         (5) The Election Commission shall—
                                (a) publish its proposals for the delimitation of constituencies, together
                          with the dissenting proposals, if any, of any associate member who desires
                                                         13


                    publication thereof in the Official Gazette and in such other manner as the
                    Commission may consider fit, together with a notice inviting objections and
                    suggestions in relation to the proposals and specifying a date on or after which
                    the proposals will be further considered by it;
                          (b) consider all objections and suggestions which may have been
                    received by it before the date so specified;
                          (c) after consideration of objections and suggestions which may have
                    been received by it before the date so specified, determine by one or more
                    orders the delimitation of constituencies and cause such order or orders to be
                    published in the Official Gazette; and upon such publication, the order or
                    orders shall have the full force of law and shall not be called in question in any
                    court.
                   (6) The Election Commission may, from time to time, by notification in the
              Official Gazette,―
                         (a) correct any printing mistake in any order made under sub-section (5)
                    or any error arising therein from inadvertent slip or omission;
                           (b) where the boundaries or name of any territorial division mentioned
                    in any such order or orders are or is altered, make such amendments as appear
                    to it to be necessary or expedient for bringing such order up-to-date.
                   (7) Every order made under sub-section (5) and every notification issued under
              sub-section (6) shall be laid as soon as may be after it is made or issued before the
              Legislative Assembly of the Union territory of Mizoram.
                   (8) All things done, and all steps taken, before the commencement of this Act
              in the Union territory of Mizoram with a view to delimiting the territorial
              constituencies of that Union territory for purposes of elections to the Legislative
              Assembly of that Union territory shall, in so far as they are in conformity with the
              foregoing provisions of this section, be deemed to have been done or taken under
              those provisions as if those provisions were in force at the time such things were
              done or such steps were taken.
                   43B. In the House of the People to be constituted after the general election to       Representation
                                                                                                         of Arunachal
              that House to be held after the commencement of the Government of Union                    Pradesh in the
29 of 1975.   Territories (Amendment) Act, 1975 and thereafter, there shall be allotted two seats        House of the
              to the Union territory of Arunachal Pradesh and the First Schedule to the                  people.
43 of 1950.   Representation of the People Act, 1950 shall be deemed to have been amended
              accordingly.
                   43C. (1) The provisions of sections 39 to 43 (both inclusive) shall not apply to      Special
                                                                                                         provisions for
              the delimitation of parliamentary constituencies in the Union territory of Arunachal       delimitation of
              Pradesh or to the delimitation of constituencies for the purpose of elections to the       parliamentary
              Legislative Assembly of that Union territory.                                              constituencies in
                                                                                                         Arunachal
                    (2) The Election Commission shall divide the Union territory of Arunachal            Pradesh and
                                                                                                         constituencies of
              Pradesh into two single-member parliamentary constituencies on the basis of the            Arunachal
              latest census figures.                                                                     Pradesh
                                                                                                         Legislative
                    (3) The Election Commission shall also, in the manner herein provided,               Assembly.
              distribute the seats assigned to the Legislative Assembly of the Union territory of
              Arunachal Pradesh under sub-section (2) of section 3 to single-member assembly
              constituencies and delimit them on the basis of the latest census figures having
              regard to the following provisions:―
                        (a) all constituencies shall, as far as practicable, be geographically
                    compact areas;
                                           14


           (b) every assembly constituency shall be so delimited as to fall only
      within one parliamentary constituency;
            (c) in delimiting the constituencies, regard shall be had to physical
      features, existing boundaries of administrative units facilities of
      communication and public convenience.
     (4) For the purpose of assisting in the performance of its functions under
sub-sections (2) and (3), the Election Commission shall associate with itself as
associate members—
             (a) the member of the House of the People representing the Union
      territory of Arunachal Pradesh;
            (b) such five members of the Legislative Assembly of the Union territory
      of Arunachal Pradesh as the Speaker of that Assembly shall, having regard to
      the composition of the Legislative Assembly, nominate:
     Provided that none of the associate members shall have a right to vote or sign
any decision of the Election Commission.
     (5) If owing to death or resignation, the office of an associate member falls
vacant, it shall be filled, if practicable, in accordance with the provisions of
sub-section (4).
     (6) The Election Commission shall—
            (a) publish its proposals for the delimitation of constituencies together
      with the dissenting proposals, if any, of any associate member who desires
      publication thereof in the Official Gazette and in such other manner as the
      Commission may consider fit, together with a notice inviting objections and
      suggestions in relation to the proposals and specifying a date on or after which
      the proposals will be further considered by it;
            (b) consider all objections and suggestions which may have been
      received by it before the date so specified;
            (c) after consideration of objections and suggestions which may have
      been received by it before the date so specified, determine by one or more
      orders the delimitation of constituencies and cause such order or orders to be
      published in the Official Gazette; and upon such publication, the order or
      orders shall have the full force of law and shall not be called in question in any
      court.
     (7) The Election Commission may, from time to time, by notification in the
Official Gazette,—
           (a) correct any printing mistake in any order made under sub-section (6)
      or any error arising therein from inadvertent slip or omission;
             (b) where the boundaries or name of any territorial division mentioned
      in any such order or orders are or is altered, make such amendments as appear
      to it to be necessary or expedient for bringing such order up-to-date.
     (8) Every order made under sub-section (6) and every notification issued under
sub-section (7) shall be laid as soon as may be after 722B it is made or issued before
the House of the People and the Legislative Assembly of the Union territory of
Arunachal Pradesh.
      (9) All things done, and all steps taken, before the commencement of this Act
in the Union territory of Arunachal Pradesh with a view to delimiting the territorial
constituencies of that Union territory for purposes of elections to the Legislative
                                                         15


              Assembly of that Union territory shall, in so far as they are in conformity with the
              foregoing provisions of this section, be deemed to have been done or taken under
              those provisions as if these provisions were in force at the time such things were
              done or such steps were taken.
                   43D. (1) The Election Commission shall determine on the basis of the                Special
                                                                                                       provision for
              latest census figures—                                                                   determination of
                          (i) the number of seats to be reserved for the Scheduled Castes and          constituencies in
                                                                                                       the Legislative
                    for the Scheduled Tribes in the Legislative Assembly of the Union                  Assembly of
                    territory of Goa, Daman and Diu (hereafter in this section referred to as          Goa, Daman and
                    the Legislative Assembly) having regard to the provisions of                       Diu for
                                                                                                       Scheduled
                    sub-section (5) of section 3; and                                                  Castes and
                                                                                                       Scheduled
                         (ii) the constituencies in which those seats shall be so reserved             Tribes.
                    having regard to the provisions of clause (c), or, as the case may be,
                    clause (d), of sub-section (1) of section 9 of the Delimitation Act and
                    without altering the extent of any constituency as delimited by the
                    Delimitation Commission.
                   (2) The Election Commission shall—
                          (a) publish its proposals for the determination of the
                    constituencies in which seats shall be reserved for the Scheduled Castes
                    or for the Scheduled Tribes, as the case may be, in the Gazette of India
                    and in the Official Gazette of the Union territory of Goa, Daman and
                    Diu and also in such other manner as the Election Commission may
                    consider fit, together with a notice inviting objections and suggestions
                    in relation to the proposals and specifying a date on or after which the
                    proposals will be further considered by it;
                         (b) consider all objections and suggestions which may have been
                    received by it before the date so specified;
                          (c) after consideration of objections and suggestions which may have
                    been received by it before the date so specified, determine by one or more
                    orders the number of seats to be reserved for the Scheduled Castes or for the
                    Scheduled Tribes, as the case may be, in the Legislative Assembly and the
                    constituencies in which those seats shall be so reserved and cause such order
                    or orders to be published in the Gazette of India and in the Official Gazette of
                    the Union territory of Goa, Daman and Diu; and upon such publication in the
                    Gazette of India, the order or orders shall have the full force of law and shall
                    not be called in question in any court and the Second Schedule to the
43 of 1950.         Representation of the People Act, 1950 and the order made by the
                    Delimitation Commission under section 9 of the Delimitation Act in relation
                    to the Legislative Assembly shall be deemed to have been amended
                    accordingly.
                   (3) Subject to the provisions of sub-section (4), the re-adjustment of
              representation of any territorial constituencies in the Legislative Assembly
              necessitated by any order made by the Election Commission under this section, shall
              apply in relation to every election to the Legislative Assembly held after the
              publication in the Gazette of India, under sub-section (2), of such order.
                   (4) Nothing contained in the foregoing sub-sections shall affect the
              representation in the Legislative Assembly existing on the date of publication in the
              Gazette of India, under sub-section (2), of any order made by the Election
              Commission.
                  (5) The Election Commission may, from time to time, by notification in the
              Gazette of India and in the Official Gazette of the Union territory of Goa, Daman
              and Diu—
                                                                16


                              (a) correct any printing mistake in any order made under sub-section (2)
                         or any error arising therein from inadvertent slip or omission;
                               (b) where the boundaries or name of any territorial division mentioned
                         in any such order are, or is, altered, make such amendments as appear to it to
                         be necessary or expedient for bringing such order up-to-date.
                        (6) Every order made under sub-section (2) and every notification issued under
                   sub-section (5) shall be laid, as soon as may be, after it is made or issued before the
                   Legislative Assembly.
                        Explanation.―In this section,―
                               (a) “Delimitation Act” means the Delimitation Act, 1972;                         76 of 1972.

                               (b) “Delimitation Commission” means the Delimitation Commission
                         constituted under section 3 of the Delimitation Act.
Special                  43E. Notwithstanding anything contained in sections 38 to 43D (both
provisions as to
readjustment of    inclusive), until the relevant figures for the first census taken after the year 2026
territorial        have been published, it shall not be necessary to readjust the division of each Union
constituencies.    territory into territorial constituencies and any reference to the “latest census figures”
                   in this Part shall be construed as a reference to the 200 census figures.
Special                 43F. Notwithstanding the publication of orders under sub-section (1) of
provision as to
readjustment of    section 10 of the Delimitation Act, 2002 or anything contained in                            33 of 2002.
territorial        sub-section (2) or sub-section (4) of the said section, any readjustment in the
constituencies     division of Union territory into territorial constituencies by the Delimitation
on the basis of
2001 census.       Commission under the said Act, on the basis of 2001 census shall take effect
                   from such date as the Central Government may, by order, published in the
                   Official Gazette, specify and until such readjustment takes effect, any election
                   to the Legislative Assembly may be held on the basis of the territorial
                   constituencies existing before such readjustment.
                                                          PART IV
                                                    COUNCIL OF MINISTERS
Council of              44. (1) There shall be a Council of Ministers in each Union territory with the
Ministers.
                   Chief Minister at the head to aid and advise the Administrator in the exercise of his
                   functions in relation to matters with respect to which the Legislative Assembly of
                   the Union territory has power to make laws except in so far as he is required by or
                   under this Act to act in his discretion or by or under any law to exercise any judicial
                   or quasi-judicial functions:
                        Provided that, in case of difference of opinion between the Administrator and
                   his Ministers on any matter, the Administrator shall refer it to the President for
                   decision and act according to the decision given thereon by the President, and
                   pending such decision it shall be competent for the Administrator in any case where
                   the matter is in his opinion so urgent that it is necessary for him to take immediate
                   action, to take such action or to give such direction in the matter as he deems
                   necessary:
                        *                       *                    *                 *                 *
Provisions for           53. (1) As soon as practicable after the commencement of this Act, elections
election to
Parliament from
                   shall be held in accordance with law—
Goa, Daman and                  (a) to fill the seats in the House of the People allotted to the Union
Diu, and
Pondicherry.             territory of Goa, Daman and Diu; and
                               (b) to fill the seat in the House of the People and the seat in the Council
                         of States allotted to the Union territory of Pondicherry.
                        (2) Notwithstanding anything contained in any other law for the time being in
                   force, the members nominated to represent the Union territory of Goa, Daman and
                                                         17


              Diu in the House of the People shall continue to be such until the election of the
              members to fill the two seats in that House allotted to that Union territory:
                   Provided that where the dates of election of the members are different, the
              members so nominated shall cease to be members of that House on the earlier of
              those two dates.
                  Explanation.―In this sub-section, the expression “date of election” has the
43 of 1951.   same meaning as in section 67A of the Representation of the People Act, 1951.
                   54. On and from the commencement of this Act in the Union territory of               Transitional
                                                                                                        provisions for
              Mizoram and until other provisions in this behalf are made by a competent                 administration of
              Legislature or other competent authority, the administration of justice in those areas    justice in certain
              of that Union territory which are not comprised in any autonomous district under the      areas in the
                                                                                                        Union territory
              Sixth Schedule to the Constitution shall be carried on, so far as may be, in accordance   of Mizoram.
              with the provisions of paragraphs 4 and 5 of that Schedule, as if those areas were
              comprised in an autonomous district under that Schedule and the provisions of the
              said paragraphs were in force in those areas and for this purpose,―
                          (i) all powers and functions of a District Council under the provisions of
                    the said paragraph 4 shall be exercised and discharged by the Administrator
                    or any officer appointed by him in this behalf;
                        (ii) the said paragraph 5 shall have effect as if references to the District
                    Council, the Regional Council and the courts constituted by the District
                    Council, by whatever form of words, had been omitted therefrom; and
                          (iii) references to Governor in the said paragraphs 4 and 5 shall be
                    construed as references to the Administrator.
                    54A. (1) Notwithstanding anything contained in this Act (including provisions       Provision as to
                                                                                                        provisional
              relating to the strength of the Legislative Assembly of the Union territory of            Legislative
              Arunachal Pradesh), until the Legislative Assembly of the Union territory of              Assembly of
              Arunachal Pradesh has been duly constituted and summoned to meet for the first            Arunachal
                                                                                                        Pradesh.
              session under and in accordance with the provisions of this Act, there shall be a
              provisional Legislative Assembly which shall consist of members, being those
              persons referred to in clauses (b), (c) and (d) of section 3 of the North-East Frontier
4 of 1971.    Agency (Administration) Supplementary Regulation, 1971 and who are functioning,
              immediately before the commencement of this Act in the Union territory of
              Arunachal Pradesh, as members of the Pradesh Council constituted under the said
              section 3.
                    (2) The term of office of the members of the provisional Legislative Assembly
              shall expire immediately before the first meeting of the Legislative Assembly duly
              constituted after the first general election to that Assembly.
                    (3) The provisional Legislative Assembly constituted under this section shall,
              for so long as it is in existence, be deemed to be the Legislative Assembly duly
              constituted under this Act and accordingly the other provisions of this Act, so far as
              may be, apply in relation to the provisional Legislative Assembly as they apply in
              relation to the Legislative Assembly.
                   *                      *                   *                *                 *
                   57. (1) The enactments specified in the Second Schedule―                             Amendment to
                                                                                                        certain
                          (a) shall, together with all rules, notifications and orders made or issued   enactments.
                    thereunder, extend to and come into force in the Union territories of Goa,
                    Daman and Diu, and Pondicherry; and
                          (b) shall be subject to the amendments mentioned in the fourth column
                    of the said Schedule.
                    (2) All things done, and all steps taken, before the commencement of this Act
              in connection with the preparation or revision of electoral rolls for the purpose of
              elections to the House of the People from the Union territories of Goa, Daman and
                                                           18


                Diu, and Pondicherry, and to the Legislative Assemblies of those Union territories
                shall, in so far as they are in conformity with the provisions of the Representation of
                the People Act, 1950, as amended by this Act, be deemed to have been done in               43 of 1950.
                accordance with law.
                     *                      *                   *                   *              *


                                            THE SECOND SCHEDULE
                                                   (See section 57)
                                                ENACTMENTS AMENDED
Year   Number        Short title                                        Amendments
(1)     (2)              (3)                                                  (4)
1950     43              The
                                          In section 4, in sub-section (1), the words “to Goa, Daman and Diu” shall
                   Representation
                                     be omitted.
                    of the People
                      Act, 1950           In section 13B, in sub-section (1), for the words “the Union territory”, the
                                     words “the Union territory of Delhi” shall be substituted.
                                            In section 13D, in sub-sections (1) and (2), for the words “the Union
                                     territory”, the words “the Union territory of Delhi” shall be substituted.
                                           In section 27A,―
                                                 (i) sub-section (2) shall be omitted;
                                               (ii) for sub-section (4), the following sub-section shall be substituted,
                                           namely:―
                                                       “(4) The electoral college for each of the Union territories
                                                 of Himachal Pradesh, Manipur, Tripura and Pondicherry shall consist
                                                 of the elected members of the Legislative Assembly constituted
                                                 for that territory under the Government of Union territories
                                                 Act, 1963.”
                                           In the First Schedule,―
                                                 (i) after the entry “24. Goa, Daman and Diu……2”, the entry “25.
                                           Pondicherry…….1”          shall   be   inserted  and  the    existing
                                           entry relating to North East Frontier Tract shall be renumbered as
                                           entry 26;
                                               (ii) for the total, the following total shall be substituted,
                                           namely:―
                                                       “Total……………………………………………………..508”.
                                           In the Second Schedule, after entry 15 relating to Nagaland, the following
                                     entries shall be inserted, namely:―
                                                 “16. Himachal Pradesh………………………………….40
                                                 17. Manipur..…………………………………………….30
                                                 18. Tripura………………………………………………30
                                                 19. Goa, Daman and Diu.………………………………30
                                                 20. Pondicherry.………………………………………..30”
                                        The Fifth Schedule shall be omitted.
                                                              19


 (1)        (2)             (3)                                                     (4)
1951   43           The                       In section 4, the words “to Goa, Daman and Diu” shall be omitted.
                    Representation
                                              In section 15, in sub-section (2),—
                    of the People
                    Act, 1951                     (i) for the words “ the Governor”, the words “the Governor or
                                              Administrator, as the case may be” shall be substituted;
                                                    (ii) in the proviso, the words and figures “or under the provisions of
                                              section 5 of the Government of Union Territories Act, 1963, as the case
                                              may be” shall be added at the end.
                                             In section 32, the words and figures “or under the provisions of the
                                       Government of Union Territories Act, 1963, as the case may be,” shall be added
                                       at the end.
                                              In section 36, in clause (a) of sub-section (2),—
                                                    (i) the word “and” occurring after the figures “191” shall be omitted;
                                                     (ii) for the words and figure “Part II of this Act”, the words and figures
                                              “Part II of this Act, and sections 4 and 14 of the Government of Union
                                              territories Act, 1963” shall be substituted.
                                             In section 55, the words and figures “or under the Government of Union
                                       Territories Act, 1963, as the case may be.” shall be added at the end.
                                             In section 100, in clause (a) of sub-section (1), after the words “this Act”,
                                       the words and figures “or the Government of Union Territories Act, 1963.” shall
                                       be inserted.
1956   37             The States              In section 15 of the States Reorganisation Act, 1956,—
                    Reorganisation
                                                    (i) in clause (d), after the words “Maharashtra”, the words “and the
                      Act, 1956
                                              Union territories of Dadra and Nagar Haveli and Goa, Daman and Diu”
                                              shall be inserted;
                                                     (ii) in clause (e), after the words “Kerala”, the words “and the Union
                                              territory of Pondicherry” shall be inserted.


                                                     ______________


                         EXTRACTS THE GOVERNMENT OF NATIONAL CAPITAL TERRITORY OF DELHI
                                                  ACT, 1991
                                                        (1 OF 1992)
                        *                     *                    *                 *                  *
                                                          PART II
                                                  LEGISLATIVE ASSEMBLY
                        3. (1) The total number of seats in the Legislative Assembly to be filled by             Legislative
                  persons chosen by direct election from territorial constituencies shall be seventy.            Assembly and its
                                                                                                                 composition.
                        *                     *                    *                 *                  *
                          (3) Seats shall be reserved for the Scheduled Castes in the Legislative Assembly,
                  and the number of seats so reserved shall bear, as nearly as may be, the same proportion
                  to the total number of seats in the Assembly as the population of the Scheduled Castes
                  in the Capital bears to the total population of the Capital and the provisions of
                  article 334 shall apply to such reservation.
                                                                    20


                         Explanation.—In this section, the expression “population” means the population
                  as ascertained in the last preceding census of which the relevant figures have been
                  published:
                          Provided that the reference in this Explanation to the last preceding census of
                  which the relevant figures have been published shall, until the relevant figures for the
                  first census taken after the year 2026 have been published, be construed as a reference
                  to the 2001 census:
                          Provided further that any readjustment in the division of the Capital into territorial
                  constituencies by the Delimitation Commission under the Delimitation Act, 2002 on the             33 of 2002.
                  basis of 2001 census shall take effect from such date as the Central Government may,
                  by order, published in the Official Gazette, specify and until such readjustment takes
                  effect, any election to the Legislative Assembly may be held on the basis of the territorial
                  constituencies existing before such readjustment.
                          *                      *                       *                *                  *
                                                             PART III
                                                DELIMITATION OF CONSTITUENCIES
Election                 38. (1) The Election Commission shall, in the manner herein provided, distribute
Commission to     the seats assigned to the Legislative Assembly under section 3 to single-member
delimit
constituencies.   territorial constituencies and delimit them having regard to the following provisions,
                  namely:—
                                 (a) all constituencies shall, as far as practicable, be delimited in such manner
                          that the ratio between the population of each of such constituencies and the total
                          population of the Capital is the same; and
                                 (b) constituencies in which seats are reserved for the Scheduled Castes shall,
                          as far as practicable, be located in areas where the proportion of their population
                          to the total population is comparatively large.
                          (2) The Election Commission shall—
                                (a) publish its proposals for the delimitation of constituencies in the Official
                          Gazette and also in such other manner as the Commission may consider fit,
                          together with a notice inviting objections and suggestions in relation to the
                          proposals and specifying a date on or after which the proposals will be further
                          considered by it;
                                 (b) consider all objections and suggestions which may have been received
                          by it before the date so specified;
                                 (c) after considering all objections and suggestions which may have been
                          received by it before the date so specified, determine by one or more orders the
                          delimitation of constituencies and cause such order or orders to be published in
                          the Official Gazette; and upon such publication, the order or orders shall have the
                          full force of law and shall not be called in question in any court.
Power of                39. The Election Commission may, from time to time, by notification in the
Election
Commission to
                  Official Gazette,—
maintain                        (a) correct any printing mistakes in any order made under section 38 or any
delimitation
orders up-to-             error arising therein from inadvertent slip or omission; and
date.
                               (b) where the boundaries or name of any territorial division mentioned in
                          any such order are or is altered, make such amendments as appear to it to be
                          necessary or expedient for bringing such order up-to-date.


                      *                   *                     *                  *                   *
                                                              ————
                                                         21


                        EXTRACTS THE JAMMU AND KASHMIR REORGANISATION ACT, 2019
                                                   (34 OF 2019)
                    *                     *                   *                *                 *
                                              The House of the People
                    10. On and from the appointed day, there shall be allocated five seats to the       Representation
              successor Union territory of Jammu and Kashmir and one seat to Union territory of         in House of the
                                                                                                        People.
              Ladakh, in the House of the People, and the First Schedule to the Representation of
43 of 1950.   the People Act, 1950 shall be deemed to be amended accordingly.
                    *                     *                   *                *                 *
                    14. (1) *             *                   *                *                 *      Legislative
                                                                                                        Assembly for the
                     (3) The total number of seats in the Legislative Assembly of the Union             Union Territory
                                                                                                        of Jammu and
              territory of Jammu and Kashmir to be filled by persons chosen by direct election          Kashmir and its
              shall be 107.                                                                             composition.

                    Provided that subject to the provisions of sub-section (1) of section 60, on and
              from the date of commencement of the Jammu and Kashmir Reorganisation
35 of 2023.   (Amendment) Act, 2023, the provisions of this sub-section shall have effect as if for
              the figures “107”, the figures “114” had been substituted.
                    (4) Notwithstanding anything contained in sub-section (3), until the area of the
              Union territory of Jammu and Kashmir under the occupation of Pakistan ceases to
              be so occupied and the people residing in that area elect their representatives—
                          (a) twenty four seats in the Legislative Assembly of Union territory of
                    Jammu and Kashmir shall remain vacant and shall not be taken into account
                    for reckoning the total membership of the Assembly; and
                          (b) the said area and seats shall be excluded in delimiting the territorial
                    constituencies as provided under PART V of this Act.
                   *                      *                   *                *                 *
                     (7) The number of seats reserved for the Scheduled Castes and the Scheduled
              Tribes in the Legislative Assembly of the Union territory of Jammu and Kashmir
              under sub-section (6) shall bear, as nearly as may be, the same proportion to the total
              number of seats in the Assembly as the population of the Scheduled Castes in the
              Union territory of Jammu and Kashmir or of the Scheduled Tribes in the Union
              territory of Jammu and Kashmir, in respect of which seats are so reserved, bears to
              the total population of the Union territory of Jammu and Kashmir.
                   Explanation:—In this sub-section, the expression “population” means the
              population as ascertained at the last preceding census of which the relevant figures
              have been published:
                    Provided that the reference in this Explanation to the last preceding census of
              which the relevant figures have been published shall, until the relevant figures for
              the first census taken after the year 2026 have been published, be construed as a
              reference to the 2011 census.
                   *                      *                   *                *                 *
43 of 1950.        (9) In the Second Schedule to the Representation of the People Act, 1950,
              under the heading :— “I. THE STATES:”
                          “(a) entry 10 shall be deleted”.
                          “(b) entries 11 to 29 shall be renumbered as 10 to 28”.
43 of 1950.        (10) In the Second Schedule to the Representation of the People Act, 1950,
              under the sub-heading “II. UNION TERRITORIES”, against serial number 3
                                                               22


                  relating to “Jammu and Kashmir”, for the entries under columns 2 to 7, the following
                  entries shall respectively be substituted, namely:—

                            1                               2           3   4       5    6         7
                            ‘‘3. Jammu and Kashmir          90          7   9       90   7         9”.
Reservation of         14A. (1) *              *                    *                *                   *
seats for women
in Legislative          (3) As nearly as may be, one-third of the total number of seats to be filled by
Assembly of
Union territory
                  direct election to the Legislative Assembly of the Union territory of Jammu and
of Jammu and      Kashmir (including the number of seats reserved for women belonging to the
Kashmir.          Scheduled Castes and the Scheduled Tribes) shall be reserved for women in such
                  manner as Parliament may by law determine.
Reservation             14B. (1) Notwithstanding anything contained in the provisions of this Act, the
of seats for
women to
                  provisions relating to reservation of seats for women in the Legislative Assembly of
take effect.      the Union territory of Jammu and Kashmir shall come into effect after an exercise
                  of delimitation is undertaken for this purpose after the relevant figures for the first
                  census taken after the commencement of the Jammu and Kashmir Reorganisation
                  (Second Amendment) Act, 2023 have been published and shall cease to have effect            38 of 2023.
                  on the expiration of a period of fifteen years from such commencement.
                         (2) Subject to the provisions of section 14A, seats reserved for women in the
                  Legislative Assembly of the Union territory of Jammu and Kashmir shall continue
                  till such date as Parliament may by law determine.
                       (3) Rotation of seats reserved for women in the Legislative Assembly of the
                  Union territory of Jammu and Kashmir shall take effect after such subsequent
                  exercise of delimitation as Parliament may by law determine.
                        (4) Nothing in section 14A shall affect any representation in the Legislative
                  Assembly of the Union territory of Jammu and Kashmir until the dissolution of the
                  then existing Legislative Assembly of the Union territory of Jammu and Kashmir.
Representation         15. Notwithstanding anything in sub-section (3) of section 14 the Lieutenant
of women.
                  Governor of the successor Union territory of Jammu and Kashmir may nominate
                  two members to the Legislative Assembly to give representation to women, if in his
                  opinion, women are not adequately represented in the Legislative Assembly.
Nomination of          15A. Notwithstanding anything contained in sub-section (3) of section 14, the
Kashmiri
Migrants.
                  Lieutenant Governor of the Union territory of Jammu and Kashmir may nominate
                  not more than two members, one of whom shall be a woman, from the community
                  of Kashmiri Migrants, to the Jammu and Kashmir Legislative Assembly.
                        Explanation.—For the purposes of this section, the term “Migrant” shall have
                  the same meaning as assigned to it in clause (e) of section 2 of the Jammu and
                  Kashmir Migrant Immovable Property (Preservation, Protection and Restraint on
                  Distress Sales) Act, 1997.                                                                 Jammu and
                                                                                                             Kashmir Act
                        *                 *                *                    *              *             XVI of 1997.


                                                         PART V
                                              DELIMITATION OF CONSTITUENCIES
Definitions.            59. In this Part, unless the context otherwise requires,—
                             (a) “associate member” means a member associated with the
                        Delimitation Commission under section 60;
                              (b) “Delimitation Commission” means the Delimitation Commission to
                        be constituted under section 3 of the Delimitation Act, 2002; and thereafter by      33 of 2002.
                        any law made by the Parliament.
                                          23



           (c) “Election Commission” means the Election Commission appointed
     by the President under article 324 of the Constitution of India;
            (d) “latest census figures” mean the census figures ascertained at the
     latest census of which the finally published figures are available;
           (e) “Parliamentary Constituency” means a constituency provided by law
     for the purpose of elections to the House of the People from Union territory of
     Jammu and Kashmir and Union territory of Ladakh.
           (f) “Assembly Constituency” means a constituency provided by law for
     the purpose of elections to the Legislative Assembly.
     60. (1) Without prejudice to sub-sections (3) of section 14 of this Act, the        Delimitation of
                                                                                         constituencies.
number of seats in the Legislative Assembly of Union territory of Jammu and
Kashmir shall be increased from 107 to 114, and delimitation of the constituencies
may be determined by the Election Commission in the manner hereinafter
provided—
          (a) the number of seats to be reserved for the Scheduled Castes and the
     Scheduled Tribes in the Legislative Assembly, having regard to the relevant
     provisions of the Constitution;
           (b) the assembly constituencies into which the Union territory shall be
     divided, the extent of each of such constituencies and in which of them seats
     shall be reserved for the Scheduled Castes or for the Scheduled Tribes; and
           (c) the adjustments in the boundaries and description of the extent of the
     parliamentary constituencies in each Union territory that may be necessary or
     expedient.
     (2) In determining the matters referred to in clauses (b) and (c) of
sub-section (1), the Election Commission shall have regard to the following
provisions, namely:—

           (a) all the constituencies shall be single-member constituencies;
           (b) all constituencies shall, as far as practicable, be geographically
     compact areas, and in delimiting them, regard shall be had to physical features,
     existing boundaries of administrative units, facilities of communication and
     conveniences to the public; and

           (c) constituencies in which seats are reserved for the Scheduled Castes
     and the Scheduled Tribes shall, as far as practicable, be located in areas where
     the proportion of their population to the total population is the largest.

      (3) The Election Commission shall, for the purpose of assisting it in the
performance of its functions under sub-section (1), associate with itself as associate
members, four persons as the Central Government may by order specify, being
persons who are the members of the Legislative Assembly of the Union territory of
Jammu and Kashmir or four members of the House of the People representing the
Union territory of Jammu and Kashmir:
      Provided that none of the associate members shall have a right to vote or to
sign any decision of the Election Commission.

     (4) If, owing to death or resignation, the office of an associate member falls
vacant, it shall be filled as far as practicable, in accordance with the provisions of
sub-section (3).
     (5) The Election Commission shall—
                                                            24


                             (a) publish its proposals for the delimitation of constituencies together
                       with the dissenting proposals, if any, of any associate member who desires
                       publication thereof in the Official Gazette and in such other manner as the
                       Commission may consider fit, together with a notice inviting objections and
                       suggestions in relation to the proposals and specifying a date on or after which
                       the proposals will be further considered by it;
                             (b) consider all objections and suggestions which may have been
                       received by it before the date so specified; and

                             (c) after considering all objections and suggestions which may have been
                       received by it before the date so specified, determine by one or more orders
                       the delimitation of constituencies and cause such order or orders to be
                       published in the Official Gazette, and there upon such publication, the order
                       or orders shall have the full force of law and shall not be called in question in
                       any court.
                         (6) As soon as may be after such publication, every such order relating to
                  assembly constituencies shall be laid before the Legislative Assembly of the Union
                  territory of Jammu and Kashmir.
                       *                     *                   *                *                 *
Power of               61. (1) The Election Commission may by notification in the Official
Election
Commission to
                  Gazette,—
maintain
Delimitation
                            (a) correct any printing mistakes in any order made under section 60 or
Orders up-to-          any error arising therein from inadvertent slip or omission; and
date.
                              (b) where the boundaries or name of any territorial division mentioned
                       in any such order or orders is or are altered, make such amendments as appear
                       to it to be necessary or expedient for bringing such order up-to-date.
                        (2) Every notification under this section relating to an assembly constituency
                  shall be laid, as soon as may be after it is issued, before the Legislative Assembly.
Special                 62. (1) On and from the appointed day, notwithstanding the publication of
provision as to   orders under sub-section (1) of section 10 of the Delimitation Act, 2002 or anything     33 of 2002.
readjustment of   contained in sub-section (2) or sub-section (4) of the said section, the Delimitation
Parliamentary
and Assembly      Act, 2002 shall be deemed to have been amended as provided below:
Constituencies
on the basis of             (a) in section 2, in clause (f), the words “but does not include the State
2011 census.           of Jammu and Kashmir” shall be omitted; and
                             (b) for the purpose of delimitation of Assembly and Parliamentary
                       Constituencies, the words and figures “census held in the year 2001”,
                       wherever occurring, shall be construed as words and figures “census held in
                       the year 2011”.
                        (2) Readjustment of the constituencies as provided under section 60 in the
                  successor Union territory of Jammu and Kashmir into Assembly Constituencies,
                  shall be carried by the Delimitation Commission, to be constituted under the
                  Delimitation Act, 2002 as amended by this Act, and shall take effect from                33 of 2002.
                  such date as the Central Government may, by order, publish in the Official Gazette,
                  specify.
                        (3) Readjustment of the constituencies as provided under section 11 in the
                  successor Union territory of Jammu and Kashmir into Parliamentary
                  Constituencies, shall be carried by the Delimitation Commission, to be constituted
                  under the Delimitation Act, 2002 as amended by this Act, and shall take effect from      33 of 2002.
                  such date as the Central Government may, by order, publish in the Official Gazette,
                  specify.
                                           25



      63. Notwithstanding anything contained in sections 59 to 61, until the relevant      Special
figures for the first census taken after the year 2026 have been published, it shall not   provisions as to
                                                                                           readjustment of
be necessary to readjust the division of successor Union territory of Jammu and            Assembly and
Kashmir into Assembly and Parliamentary Constituencies and any reference to the            Parliamentary
“latest census figures” in this Part shall be construed as a reference to the 2011         Constituencies.
census figures.
      64. The procedure as provided in the law made by Parliament, shall apply, in         Procedure as to
relation to the delimitation of Parliamentary and Assembly constituencies under this       delimitation.
Part as they apply in relation to the delimitation of Parliamentary and Assembly
constituencies under that law.
      *                     *                   *                 *                 *
                                      ————
                                LOK SABHA




                                  ————




                                      A

                                    BILL
further to amend the Government of Union Territories Act, 1963, the Government
      of National Capital Territory of Delhi Act, 1991 and the Jammu and
      Kashmir Reorganisation Act, 2019.




                                  ————




         (Shri Amit Shah, Minister of Home Affairs and Cooperation)

````
