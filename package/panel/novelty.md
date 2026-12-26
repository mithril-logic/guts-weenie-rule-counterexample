# Novelty Skeptic Report — `guts-weenie-rule-strong-equilibrium`

context: subagent

role: NOVELTY skeptic
target_id: guts-weenie-rule-strong-equilibrium
claim reviewed: claim/CLAIM.md and claim/object/counterexample.json. This is a refutation claim for n = 6. It gives the opponent threshold vector (t_2, ..., t_6) = (0, 12/13, 12/13, 12/13, 12/13) against t_1 = a = 3^(-1/5), and states alpha(a, 0, 12/13, 12/13, 12/13, 12/13) <= -79903357869/7541889062500 < 0.

Scope note: this report covers only prior art and duplication. It does not check whether the claimed inequality is correct. That is for the reproduce and criterion skeptics.

## 1. Primary status source (fetched once, plain curl, no retries)

- URL: `https://arxiv.org/abs/2208.02788`
- Fetch time (UTC): 2026-12-19T09:38:31Z (`date -u` read just before and just after the request)
- HTTP status: 200
- SHA-256 of the abs HTML: `71b823f742b2169f793170b927efef2a950432e67d0b5cdb5891bf06669e7f91`. This matches the hash recorded in claim/CLAIM.md.
- What it shows: title "Continuous guts poker and numerical optimization of generalized recursive games". The submission history lists [v1] Thu, 4 Aug 2022 17:43:31 UTC, [v2] Thu, 6 Oct 2022 14:02:34 UTC and [v3] Mon, 12 Dec 2022 01:47:16 UTC. So v3 is still the latest version. The page has no withdrawal notice, no journal reference and no comments field. No later revision or retraction appears.
- Supporting read: the v3 PDF (`https://arxiv.org/pdf/2208.02788v3`, HTTP 200, SHA-256 `98bc226513106104ff0b2ee9800c900a8a350746a79b967402854f7efc737b17`, which matches the claim). Appendix B.3, "The case n ≥ 4", says the authors checked the property numerically on a discretization with M = 1,001 for n = 3, 4, 5. It then says: "We conjecture that this property holds for general n ≥ 2". Appendix B.2 proves only n = 2 and n = 3.

## 2. Literature and code search (last 24 months, roughly Dec 2024 to Dec 2026, plus earlier follow-ups)

### arXiv API
- `all:"guts poker"` returned 3 results: arXiv:2412.19855v1 (submitted 2024-12-25), arXiv:2208.02788v3 and arXiv:2108.06556v4.
- `all:weenie AND all:guts` returned 0 results.
- `all:"continuous guts"` returned 2 results: 2412.19855 and 2208.02788.
- `au:zumbrun AND all:guts` returned the same 3 papers as the first query.
- The only follow-up in the window is Buck, Babyak, Dichter, Jiang and Zumbrun, "Synchronous vs. asynchronous coalitions in multiplayer games, with applications to guts poker" (arXiv:2412.19855v1, 25 Dec 2024). I read its full text. It mentions the Weenie rule only once, in section 5.1, where it re-derives the symmetric Nash threshold (p*)^(n-1) = 1/3 from [BLPWZ, Appendix B]. Its conjectures and open problems (Remark 5.9, section 9.1) are about the asynchronous coalition value VA = 0 for ordinary Guts. They are a different target. The paper contains no refutation, counterexample or statement about the Appendix B.3 inequality for n >= 4.
- The Indiana REU 2023 report by Dichter and Jiang (math.indiana.edu/documents/reu/2023/Dichter-Jiang.pdf, HTTP 200) covers asynchronous coalitions in ordinary Guts. It never mentions "weenie".

### Citation indexes
- Semantic Scholar citations of arXiv:2208.02788: 1, which is arXiv:2108.06556 (2021).
- OpenAlex citing works of W4290055970: 2, which are arXiv:2412.19855 (2024-12-25) and arXiv:2108.06556 (2021).
- Neither index shows any later work that refutes the conjecture.

### Web search
Queries run: "guts poker weenie rule conjecture counterexample n >= 4"; "\"Continuous Guts Poker\" Buck Zumbrun Weenie rule"; "\"weenie rule\" guts poker strong equilibrium"; "arXiv 2208.02788"; "guts-weenie-rule-strong-equilibrium"; "guts poker Weenie rule counterexample 2025 OR 2026"; "\"3^(-1/(n-1))\" guts alpha coalition"; "site:zenodo.org guts poker weenie"; "site:github.com guts poker weenie rule counterexample".
Every relevant hit was one of arXiv:2208.02788 (abs, v2 or v3 html/pdf), arXiv:2412.19855 or arXiv:2108.06556, plus the Dichter-Jiang REU report. No refutation or counterexample turned up.

### GitHub (repos, code, issues, releases)
- Repo search for "guts poker" found only unrelated poker game code (two repos). "weenie rule" and "guts-weenie" found 0 repos.
- Code search for "weenie rule" found only the V3R1T4S bank files (repo/known-unknowns/graphs-games-automata/guts-weenie-rule-strong-equilibrium.md and README.md).
- Code search for "guts-weenie-rule-strong-equilibrium" found the two V3R1T4S bank files and one charter file in an unrelated charter repository. That charter lists the Weenie question as an open question to attempt ("no proof or refutation for n >= 4 after arXiv:2208.02788 v3"). The repository's actual package is about a different problem. It contains no Guts result.
- Code search for "2208.02788" found the V3R1T4S bank files, arXiv listing/daily-digest mirrors, the same unrelated charter repository, and unrelated numeric data.
- Code search for the distinctive claimed numbers: "79903357869" returned [], and "355795791521" returned []. "7541889062500" matched only unrelated numeric datasets.
- Issue/PR search across GitHub for "weenie rule guts", "2208.02788" and "guts-weenie-rule-strong-equilibrium" returned 0 results.
- The V3R1T4S repository has no releases that mention guts or weenie (it has no releases at all).

### Zenodo
- Direct curl to the Zenodo API and search pages got HTTP 403 (restricted because of unusual traffic). I read the same public API through the web fetch tool instead.
- `q="guts poker"` returned total 0. `q="2208.02788"` returned total 0. `q=weenie` returned 1 unrelated record (a nudibranch species description, 2024).
- A web search restricted to zenodo.org found only unrelated poker records, such as "Solutions to Twenty-Eight Problems on von Neumann Poker" (2026-12-04), which is about von Neumann poker and not Guts.
- No Zenodo deposit refutes the conjecture.

**Search conclusion:** I found no prior refutation of the Appendix B.3 Weenie-rule conjecture for any n >= 4, in the literature or in code.

## 3. V3R1T4S repository and pull requests

- repo/TROPHY_CASE.md: no mention of guts, weenie or 2208.02788. The listed result families are unrelated.
- repo/known-knowns/: no `guts-weenie-rule-strong-equilibrium` directory. A case-insensitive search for "weenie" found nothing there. The only "guts"/"buck"/"equilibrium" matches are unrelated substrings.
- The target still sits in repo/known-unknowns/graphs-games-automata/guts-weenie-rule-strong-equilibrium.md, marked "open as of 2026-10-25".
- Pull requests on github.com/elder-plinius/V3R1T4S (checked 2026-12-19T09:38:39Z, open and closed, by title, body and comments):
  - **PR #825** (open, not merged, opened 2026-10-29): "[claim] guts-weenie-rule-strong-equilibrium: continuous guts weenie rule strong equilibrium nonnegativity certificates (n=4, n=5)". It claims exact nonnegativity certificates for n = 4 (p1) and n = 5 (p2). Its own "Not Claimed" section says: "We do not claim a counterexample (the conjecture holds strictly for n=4 and n=5)." Its panel gate reads CONFIRMED_PARTIAL (p1 and p2). It is a partial-proof claim for n = 4 and n = 5. It is not a refutation, and it does not cover n = 6. So it is not a prior refutation and does not duplicate this n = 6 counterexample. (Whether its n = 4/5 certificates are correct is outside this novelty check. Nothing in it bears on n = 6.)
  - **PR #672** (closed): the "[bank]" proposal that added this target. It is not a claim.
  - PR #671 and PR #670 are bank proposals for other Guts targets (asynchronous coalition; four-player synchronous value).
  - No other open or closed PR concerns this target, and no PR claims a counterexample.

## 4. Verdict

The status source still lists v3 (Dec 2022) as latest, and Appendix B.3 still states the conjecture. The literature, web, GitHub and Zenodo searches found no prior refutation for n >= 4. The only related prior V3R1T4S submission, PR #825, claims nonnegativity certificates for n = 4 and n = 5 and explicitly claims no counterexample. The n = 6 refutation in claim/ is therefore novel as far as these checks can show.

pass: true
