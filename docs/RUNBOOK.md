# Theographia batch runbook (for Claude, including unattended scheduled runs)

One run = one batch of 5 articles, written, reviewed, audited, merged. Jonathan McGill (owner, a math teacher, not a developer) authorized this on 2026-12-15: Claude may merge its own batch pull requests and its own review corrections after self-audit. He does not review articles himself, so the review in step 5 is the only review. Do it properly.

If anything below cannot be done, STOP, leave the repo untouched on `main`, and say why in the final message. Never work around a failure by guessing.

## 0. Start
1. Attach the repo with push access (`add_repo`, owner `theographia`, repo `theographia`, access `push`), clone it, register it.
2. Read the project doc `claude/current-status.md` (Projects tool) for the current state and decisions. Read the project instructions too.
3. `git checkout main`, sync, then `git checkout -b batch-NN-short-name`.
4. Confirm the Bible connector works (fetch John 3:16 with `get_verse`, translation BSB). If it does not, STOP: never quote Scripture from memory.
5. Make a task list. Say in one line which reading you took if anything was ambiguous.

## 1. Pick the batch
`python3 scripts/next-batch.py 5` prints the next 5 article IDs, titles, categories, prerequisites and related titles. The order is the index's order: the fixed first 26 (done), then remaining P0, P1, P2, with unfinished prerequisites inserted first. IDs and titles come from `sources/article-index.csv` and are never changed or invented.

Folder: the script prints it. Theology & Doctrine goes to `systematic-theology`, except apologetics, philosophy of religion, natural theology, faith and reason and the problem of evil, which go to `apologetics-and-philosophy`.

## 2. Research (Gate B)
- **Source rule (Jonathan, 2026-12-22; applies to every new footnote and overrides anything below that conflicts):** cite only (a) anything whose supporting text you can open and verify yourself from an official or authoritative source (public-domain works, official church and institution pages, publisher or journal pages), or (b) books in Jonathan's own libraries (Calibre, Google Drive, Logos, or files he attaches), and then only after reading the relevant passage there. Do not add any other copyrighted book, even if it is already in the register. His Calibre library is readable in any session, scheduled runs included, through the Google Drive connector (folder "Calibre Library"; the folder id and search tips are in `claude/current-status.md`). If Drive is unavailable, use only (a) and say so in the PR.
- Cite ONLY works in `sources/register.json` (see `sources/README.md`). To add a work: verify the ISBN in Open Library (title, publisher, year must match), add it to `register.json`, run `node scripts/check-citations.mjs`, regenerate the table with `--table`. Never guess a year, edition, publisher or locator. Cite works, not chapters or pages.
- Online primary texts: CCEL, Vatican, Fordham. The Christian Open Library connector's `check_quote` can verify a quotation word for word. Quote a non-Scripture source only if verified that way (or from the text itself); otherwise paraphrase.
- Keep claims at the level of the sources. Consensus claims plainly; contested claims tied to a named scholar or tradition.

## 3. Draft (Gate C)
Follow the standard exactly. Use an existing article of the same kind as the template (for example `src/content/docs/systematic-theology/grace.md`).
- File name: lowercase hyphenated title slug, no ID. Front matter exactly: `title`, `description`, `id: "THG-####"` (quote the title if it has a colon). No H1 in the body.
- Sections, in this order: `## Quick Summary`, `## Core Concepts` (or a topic-specific second heading), `## Historical Context`, `## Key Scripture References`, `## Where Things Stand`, `## Related Articles`, `## Selected Bibliography`.
- Related Articles: exact titles from the index. Link only pages that exist; list the rest as plain text.
- **No repeated boilerplate (2026-12-21).** Fairness statements, "page references are not given", the BSB public-domain note and "planned titles are not linked" live on `/how-we-work/` only. Do not write them in articles, even if an older draft did.
- **Historical Context does not repeat the second section.** It gives the sequence of events the second section has not already told; point back rather than retell.
- **Reader-report rules (Jonathan, 2026-12-21, from an outside reader's report):**
  - Hook: the first two sentences of the Quick Summary invite (a concrete stake, tension, reversal or scene already in the article); the definition follows.
  - Closing: put `## Where Things Stand` after Key Scripture References and before Related Articles, two or three sentences: what is agreed, what is disputed, why it matters. No new facts there.
  - Related Articles: 5 to 7 entries, published pages linked first (always include pages linked in the body), at most 2 to 3 planned titles as plain text.
  - Block quotes: at most two Scripture block quotes in a row; turn the rest into references in prose. Keep any inline Scripture quotation exact and labelled (BSB) with its reference.
  - Gloss background words in plain words at first use (gentile = non-Jew, canon, covenant, apostle, indulgence, Filioque, scholastic, ecumenical).
  - Let a topic's natural shape bend the template, but keep the seven H2 headings in order.
- Whenever the text says "the article on X": link it if X is published, otherwise say "a planned article".
- Tone: scholarly, plain, even-handed. Each tradition in its own terms (what a tradition teaches versus what historians can show). No false balance on settled matters. Sensitive topics (other religions, groups outside historic Christianity, ethics, sexuality, life and death) get extra care and the fairest wording.
- Scripture quotes: fetch each verse with the Bible connector (BSB), copy exactly, block-quote with the reference and `(BSB)` on its own `>` line:
  ```
  > Verse text.
  >
  > John 3:16 (BSB)
  ```
  Keep quotes short (about 3 to 6 per article). Never quote the deuterocanon; give the reference only.
- About 1,800 to 2,400 words per article.

### 3a. Wikipedia-style notes (standard v2, approved by Jonathan 2026-12-17)
Model: `src/content/docs/systematic-theology/trinity.md`.
- Keep the Quick Summary to one short opening paragraph.
- Put numbered notes after claims that rest on a source: write `[^id]` after the sentence (id = the register id, e.g. `[^kelly-ecd]`) and define each at the very end of the file as `[^id]: Author. *Title*. Place: Publisher, Year.` Cite only works in `sources/register.json`, at work level. No page, chapter or section locator unless you have the text in front of you.
- If a claim has no register source you can verify, either add and verify the work first, or soften or remove the claim. Do not leave `source needed` flags. Never invent a source.
- Link the first mention in the text of every published article (division folder path, e.g. `/church-history/ecumenical-councils/`). No self-links. Check the target file exists.
- Selected Bibliography stays, as further reading.

### 3b. Picture (REQUIRED, Jonathan 2026-12-21; the audit fails without it)
Every article must have one public-domain picture in its infobox (artwork, manuscript, icon or old print; no photographs of living people). For each article, search Wikimedia Commons for a relevant file marked Public domain or CC0, then write a specs file and run `python3 scripts/add-article-images.py specs.json` from the repo root. The script refuses any other license, shrinks the image, saves it under `public/images/articles/` and updates `src/data/article-images.json`. Write a short, accurate caption (what the picture is, who made it, roughly when). Never use a picture whose license you have not seen. If Commons answers HTTP 429, wait and retry with longer pauses (one request every 15 to 20 seconds, several minutes between rounds); look up many files in one request. If no picture can be had after a fair try, do NOT merge the batch: leave the PR open, say which article lacks a picture, and send a push notification. Also, if `python3 scripts/pictures-missing.py` lists older articles without a picture, add those first when Commons is responding.

### 3c. Links and glossary after the articles are written (cheap, mostly scripted; Jonathan 2026-12-21)
1. **Link pass.** Run `python3 scripts/link-pass.py` (preview), then `python3 scripts/link-pass.py --apply`. It links the first mention of every live article's title in all articles (so the older articles link to the new ones, and the new ones to the old), plus the phrases in `src/data/link-aliases.json`. When a batch publishes an article about a person or concept that is usually mentioned by a short name (for example Moses, Peter, Calvin, Wesley, Aquinas), add that name to `link-aliases.json` first, with the article's address, and rerun. Skim the diff for wrong catches (look-alike names, quotations) and fix them by hand. The script also links every article title that a sentence points to ("See Grace", "the article on Creation", "It builds on Christian Theology"), even if that article is linked earlier on the page. Short everyday forms matter as much as titles: "Orthodox", "the Fathers", "the Bible", "the Reformers" and "God" are all on the alias list (Jonathan, 2026-12-23).
2. **Glossary.** Run `python3 scripts/glossary-candidates.py`. From the list pick only real technical terms that readers of the new articles would need (usually 3 to 10 per batch; ignore names of people, places and books). Add each to `src/data/glossary.json` with a definition of one or two sentences in your own words (not copied from a dictionary), `article` set to the exact title of the best live article, `varies: true` where traditions differ, `match` listing every spelling to detect, and `hover: false` for very common words. Check each definition against the three dictionaries in the project docs (`project_search`) where they cover it; list in the PR any term you could not check. This check is required (Jonathan, 2026-12-22). It includes terms drafted by other tools, such as Freebuff, which cannot see the dictionaries: Claude checks those before merging.
3. Run `python3 scripts/glossary-coverage.py`. Aim for at least 30 terms with pop-ups in an ordinary article (short biographies may have fewer). Jonathan wants the glossary large (2026-12-22): define every theological, church or Bible-study word a general reader might not know, and list everyday forms in `match` (monastic, monks). Use `skip` for longer phrases that mean something else ("prime minister"), and `cs: true` where capitals matter (Lent). Include both in the same batch pull request. The audit and build must still pass. List the new terms and the number of links added in the PR description.

### 3c-2. Wikipedia links for background topics (Jonathan 2026-12-22)
Run this AFTER the link pass, so our own articles come first.
1. **Which kind of link.** Use the first that fits: a live Theographia article; Wikipedia as a stand-in for a planned person, event, book or church (step 4); the glossary for concepts; for any other named place, person, people, empire, institution, book, event or idea, Wikipedia. **Link generously (Jonathan, 2026-12-22):** well-known places and rulers are linked too, and there is no limit per article, only the first-mention rule. Never write an article on a background topic that is not in the index.
2. **Preview, then apply.** `python3 scripts/wikipedia-links.py <the new files>`, read every line (is this the right place or person in this sentence?), then the same with `--apply`. It links first mentions only, and only names on the approved list `src/data/wikipedia-links.json`. Fix wrong catches by hand and add an `after`, `before` or `by_article` rule to the list so they do not come back (for example, Georgia the country or the colony, or a city name that stands for a church council). Add `"of": true` to a name that may follow "X of" (the God of Israel). Watch for part of a longer name being linked ("[Dead Sea] Scrolls", "[Salvation] Army"): put the longer name on the list. A people, language or tradition is linked too: Jews and Jewish, Israel, Greek, Hebrew, Syriac, the East and the West, evangelical, Muslim. Then look for names in the new articles that are not on the list yet and add them.
3. **Adding a name.** Add it to the list with the exact Wikipedia page title  and priority 1, then run `python3 scripts/wikipedia-links.py --check --fix`. A name is not used until that check has confirmed its page and written the date. Read the description it prints: is it the right subject? The check refuses article titles, link aliases and glossary terms. If Wikipedia answers "too many requests", wait and try later.
4. **Planned topics.** Names with a `planned` ID on the list (Moses, Thomas Aquinas, the Crusades) link to Wikipedia only until our own article is live. After writing new articles, and BEFORE the link pass, run `python3 scripts/wikipedia-links.py --retire`: it switches those links from Wikipedia to our page for every article that is now live. The link pass then adds the rest. The audit fails if a stand-in is left behind. Phrases such as "a planned article on X" stay unlinked.
5. `python3 scripts/wikipedia-links.py --audit` must print 0. Wikipedia is never a source: no links in notes, bibliographies, headings or quotations.

### 3d. Audit backlog (two live articles per run; Jonathan 2026-12-21)
After 3c, open `docs/AUDIT-BACKLOG.md` and take the first two unchecked articles. Check every listed lead against sources (use the register; verify and add a source if needed), fix what is confirmed, soften or remove what cannot be sourced, and leave correct text alone. Tick the item with a short note. No `source needed` flags. Keep these edits in the same pull request, run the audit and build again, and list in the PR what was fixed, what was already correct and what could not be verified. If this step fails, skip it and still merge the new articles only if they pass on their own.

## 4. Mechanical audit (Gate E)
1. Save every fetched verse in a file `verses.json` kept outside the repo (scratchpad): `{"John 3:16": "exact BSB text", ...}`.
2. `python3 scripts/audit-articles.py --verses verses.json <the 5 files>` must print `PROBLEMS: 0`. Also run `python3 scripts/date-check.py` and `python3 scripts/date-check.py --compare`: give each date they list a footnote or a reason, and settle any two articles that disagree. When sources disagree about a date, say so in the article. Then check every Bible quotation and reference against the full BSB text: `curl -sL https://bereanbible.com/bsb.txt -o /tmp/bsb.txt` and `python3 scripts/bsb-check.py /tmp/bsb.txt`. Set-off quotations must all match; read each "INLINE" item it lists. Put quotation marks only around words seen in the source: never around a paraphrase.
3. `python3 scripts/wikipedia-links.py --audit` must print 0. `npx astro build` must pass. `node scripts/check-citations.mjs` and `node scripts/check-citations.mjs --articles` must pass.

## 5. Review pass (Gate D, internal; this is the real check)
Re-read each article as an adversary looking for errors. Do not skim. For each article check:
- Every date, name, council, office and attribution (who said or wrote what). If you are not certain, soften or remove it. Remember an earlier review caught: a wrong claim about which Bibles the medieval West used; invented "articles" that did not exist.
- Every quoted phrase that is not Scripture: verified, or turned into a paraphrase.
- Every "the article on ..." and Related Articles entry: link if published, "planned" if not. No self-links.
- Fairness: would a thoughtful member of each tradition recognize the description? Any "all Christians" or "always" that is too strong? Any claim that really belongs to one tradition stated as general?
- Consensus claims the register's sources can support; contested claims named as contested.
- Cross-check: does it contradict an already-published article?
Fix what you find, then re-run section 4. Check that every note id used has a definition and every note supports the sentence it follows. Make a list of claims you could not verify (for the PR).

## 6. Commit, pull request, merge
0. Run `python3 scripts/update-recent.py` and commit `src/data/recent.json` with the batch (it feeds the home page's Recently added list; it needs the git history of the repo, so do not use a clone shallower than the last few days).
1. One commit per article: `Add article: <Title> (THG-####)`. A separate commit for link updates in older articles (turn plain-text Related Articles and "article on" mentions of the new pages into links).
2. `git -c push.negotiate=true push -u origin <branch>`.
3. Open ONE pull request with `gh api repos/theographia/theographia/pulls --input pr.json` (`gh pr create` is blocked). Body: the 5 articles; `review_status` (gates A, B, C, D self-review done and NOT independent, E done, F preview not viewed); the self-audit results; the list of unverified claims; plain-text related titles; "Merged by Claude under Jonathan's standing authority (batches of 5, self-audited and reviewed)".
4. Merge only if all of section 4 and 5 passed: `gh api -X PUT repos/theographia/theographia/pulls/N/merge -f merge_method=merge -f commit_title="Merge pull request #N from theographia/<branch>"`. If anything failed and cannot be fixed, do NOT merge; leave the PR open and say why.

## 7. Finish
- Update `claude/current-status.md` (Projects tool, `edits`): batch merged, PR number, articles, how many are live, anything flagged as sensitive or unverified. Keep it short.
- Final message: the 5 titles, PR number and merged or not, anything that needs Jonathan's attention. Two or three plain sentences.

## Never
- Push to `main`, delete anything, connect accounts, or change an article ID or title.
- Quote Scripture or a source from memory.
- Cite a work that is not in the register or add a page/chapter you have not read.
- Disable or filter a check so it passes.

## Title page
Its questions, facts, reading paths and dates are in `src/data/home.json`. A question must be answered in the article it names, and a fact must be stated there; if an article's text changes, check its entries. The build stops if a title in that file is not a published article. The featured article shows the first two sentences of its Quick Summary, so those must make sense on their own.
