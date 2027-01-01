# SHIP 14 PORTFOLIO PATCH KIT — 2026-11-14

Prepared for Evelyn Caro by Z, from her work order ("i have work for you now z") and the
two uploads: `AI-WORKLIST-FOR-Z.md` (the local AI collaborator's worklist) and
`PORTFOLIO-AUDIT-2026-11-14.md` (the DeepSeek audit). Nothing here was pushed, submitted,
or contacted — every network step is hers, written out below (L6).

## 0. Scoreboard

| Worklist task | Status | Where |
|---|---|---|
| Task 1 — Quartermaster banner | DONE, returned | `download/ship14-quartermaster-public.svg` + `.png` render |
| Task 2 — narrative into the book | DONE, committed | `lookbook.html` Ship 14 spread, commit `1497669` |
| Task 4 — manifest / tracker alignment | DONE (book part) | `ships/manifest.json` suite.ship14, same commit |
| Task 3 — white paper DOIs (no repos) | STAGED | Section 4 — runs after Ship 14 is live, per the worklist's own order |
| Task 5 — audit + page fixes | PARTLY STAGED | Section 5 — corrections of record; audit PDF due after the fixes deploy |

The Zenodo release was blocked on Task 1. It is unblocked.

## 1. The banner (Task 1) — what changed

Only the text layer. The graphics are untouched: crate, refusal seal, lens, frame, dark
blue `#0b1f3a`, Courier text — byte-identical to the original.

- Header rebuilt to the Registry of Marks, three lines like the ship 12/13 banners:
  `A MIRROR OF MY BECOMING™ TOOLS:` / `QUARTERMASTER™` / `SHIP 14`
- Subtitle `the cargo gate — nothing personal rides` and the tagline
  `no ML · no confidence scores · no guessing · refusal is loud` — unchanged
- `<title>` and `aria-label` now carry the full umbrella name
- Verified: rendered 800x450, 775 distinct colors, visual check clean

Two copies exist: `download/ship14-quartermaster-public.svg` (for her Mac) and the repo
root of the portfolio clone (for the spread image). The ship 14 repo copy happens in
Step 2 below.

## 2. The book (Tasks 2 + 4) — already committed in the portfolio clone

Commit `1497669` on `master`, exactly three files, nothing else staged:

- `lookbook.html` — Ship 14 spread inserted BEFORE Ship 13 (book order, newest first).
  `data-toc-parent="Tools"`, TOC child `Quartermaster™ · the cargo gate — nothing
  personal rides`. The TOC builds itself from those attributes; no TOC edit was needed.
  Narrative is verbatim from `SHIP14-NARRATIVE.md` (found intact in the ship 14 repo —
  the worklist believed it was removed; it was not).
- `ships/manifest.json` — `suite.ship14` added, every field from `SHIP14-NARRATIVE.md`,
  `synced: 2026-11-14`. JSON re-validated after the edit. records-sync would regenerate
  this from the lookbook on push; the manual entry makes the two agree immediately, so
  the drift check has nothing to refuse.
- `ship14-quartermaster-public.svg` — copied to the repo root (the spread's image).

Verification of record: div balance 166/166, ship 13 spread intact, ship 14 anchor
appears once, banner checksum identical in both locations, narrative verbatim.

One reserved slot: the DOI badge is a comment in the spread — no DOI invented. The two
ship 14 links (`view live` / `github`) activate the moment she pushes the repo in Step 2.

## 3. What she runs, in order

### Step 1 — push the portfolio (one command)

The commit already exists. From the portfolio clone folder:

```bash
git push origin master
```

If her machine's clone is the live one instead: pull, or apply the paste blocks at the
bottom of this kit and commit there — the blocks are exact.

### Step 2 — create and push the Ship 14 repo (hers, browser + terminal)

1. github.com -> New repository: `a-mirror-of-my-becoming-ship14-quartermaster`,
   Public, every initialize checkbox UNCHECKED.
2. From the ship 14 repo folder:

```bash
cp <path-to-download>/ship14-zenodo.json .zenodo.json
printf 'node_modules/\n.next/\ndb/\n*.log\n.env\n' > .gitignore
git init -b main
git add -A
git commit -m "Ship 14 — Quartermaster v1.0.0: the cargo gate (AGPL-3.0 + commercial)"
git remote add origin https://github.com/qaevelyn/a-mirror-of-my-becoming-ship14-quartermaster.git
git push -u origin main
git tag -a v1.0.0 -m "Ship 14 — Quartermaster v1.0.0"
git push origin v1.0.0
```

3. Releases -> Draft a new release -> tag `v1.0.0` -> Publish.

`ship14-zenodo.json` (in `download/`) is the Zenodo metadata, schema-identical to Ship
13's, description verbatim from the narrative. Note: the ship 14 repo has no
`.zenodo.json` yet — ships 12/13 carried one; this closes that gap. The full AGPL text
(34 KB) is already in the repo, unlike ships 12/13 which cite it by URL.

### Step 3 — Zenodo DOI (hers, one-time + per-repo)

1. zenodo.org -> Log in with GitHub (official flow).
2. Account -> GitHub -> flip the switch ON for the ship 14 repo only.
3. The release mints the DOI automatically; it appears in the dashboard within a minute.

### Step 4 — send Z the DOI

Z wires: the lookbook badge (slot reserved in the spread), the console fleet ledger,
the estate record, the corpus manifest. Same flow as ships 11/12/13.

## 4. Task 3 staged — the white paper DOI plan (no repos, after Ship 14 is live)

The manifest of record (`white-papers/manifest.json`) holds **25 papers**, every `doi`
slot empty. The worklist said 26 minus a tombstoned duplicate; the manifest says 25
total. Nothing was guessed or deleted — the two counts reconcile only if one of the 25
is the tombstone, and that ruling is hers. The likely pair, flagged not tombstoned:
`White_Paper_AI_Platform_Comparison` and `comparative` (same subject family).

The 25, verbatim from the manifest (DOI slot on each):

| # | id | title | doi |
|---|---|---|---|
| 1 | the-class-of-the-prep-sheet | The Class of the Prep Sheet | pending |
| 2 | the-tester-is-the-target | The Tester Is the Target | pending |
| 3 | enhancement-not-replacement | Enhancement Not Replacement: What Limitless Got Wrong About the Pill | pending |
| 4 | who-decides-when-the-model-lies | Who Decides When the Model Lies | pending |
| 5 | three-days-of-silence | Three Days of Silence | pending |
| 6 | the-missing-link | The Missing Link: Resilience-Engineered Bridging of a SQLite Mail Archive into a Local Vector Store | pending |
| 7 | tourist-to-student | From AI Tourist to Student Of and With AI | pending |
| 8 | the-cache-is-not-the-corpus | The Cache Is Not the Corpus™: Nineteen Deaths, Zero Losses, and the Asymmetry That Decides What an Archive Is | pending |
| 9 | it-scaled-the-fence | It Scaled the Fence™: What the OpenAI Agent Did to Australia, and Why the Containment Model Is Broken | pending |
| 10 | who-tests-the-testers | Who Tests the Testers? | pending |
| 11 | samaritan-is-here | Samaritan Is Here: What Person of Interest Knew in 2011, What It Missed, and What the Builder's Lens Sees Now | pending |
| 12 | sovereign-recursive-improvement | Sovereign Recursive Improvement | pending |
| 13 | the-ai-cartel-and-the-sovereign-response | The AI Cartel and the Sovereign Response | pending |
| 14 | chatgpt-case-study | Case Study: ChatGPT — From Reliance to Rejection | pending |
| 15 | white-paper-methodology | White Paper Methodology | pending |
| 16 | aisha-case-study | White Paper: A Case Study in AI Collaboration | pending |
| 17 | sovereign-ai-vs-silicon-valley | Sovereign AI vs. Silicon Valley: A Different Origin Story | pending |
| 18 | White_Paper_AI_Platform_Comparison | White Paper: AI Platform Comparison for Sovereign Archive Development | pending |
| 19 | comparative | Comparative: From Sovereign to Extractive — A Field Report on AI Platforms | pending |
| 20 | methodology | Methodology: Stress-Testing AI Systems for Reliability and Sovereignty | pending |
| 21 | aws-case-study | Case Study: AWS — The Maze | pending |
| 22 | google-case-study | Case Study: Google AI Studio and Gemini NotebookLM — The Failures | pending |
| 23 | record-changelog | Record Changelog | pending |
| 24 | deepseek-case-study | Case Study: DeepSeek — The Benchmark | pending |
| 25 | manus-case-study | Case Study: Manus — From Loyalty to Betrayal to Sovereignty | pending |

Plan, on her GO after Ship 14 is live:

1. She rules the tombstone (or says "mint all 25").
2. Z generates a standalone PDF per paper from `white-papers/*.md` (all 25 sources are
   in the repo mirror), title page exactly
   `A Mirror of My Becoming™ Publication: [Title of Paper]` — ™ on the umbrella prefix;
   in-title marks like `The Cache Is Not the Corpus™` preserved as written.
3. She uploads each PDF directly to Zenodo (no GitHub repos — her directive of record).
4. DOIs come back to Z; the `doi` fields in `white-papers/manifest.json` get filled (the
   sync-manifest workflow rebuilds feed.xml from them), and the tracker page follows.

## 5. Corrections of record vs the DeepSeek audit (L2)

1. **toc/ and services/ reader controls are NOT missing.** Both pages carry the zdoor
   reader controls — zoom A-/A/A+, night reading toggle, "Read to you" speech — marked
   "stage 3, 2026-10-26" in the page source. The audit's "lacks day/night zoom and
   read-aloud" is stale. Verified in this mirror today.
2. **The services/ ™ claim is half right.** `<title>` and the footer carry
   `A Mirror of My Becoming™`. What is genuinely missing: the visible page header
   (kicker + h1) never states the umbrella name. One-line fix, queued: put
   `A Mirror of My Becoming™` in the visible header of `services/index.html`.
3. **The paper count is 25, not 26.** See Section 4. Tombstone unidentified; flagged
   pair awaits her ruling.
4. **lane-promoter.yml is not in this clone's workflows** (present: bad-pr, close-tests,
   records-sync, sync-manifest). The Quartermaster integration step —
   `LANE_PROMOTER_PATCH.yml`, paste into the promote job before the promotion step —
   sits ready in the ship 14 repo, waiting for that workflow to exist on the live repo.
   Task 4's "align the tracker": the only tracker file in the repo is
   `white-papers/white-paper-tracker.md` (DOI bookkeeping lands there at mint time);
   the ships side is governed by lookbook -> records-sync, which Section 2 aligns.

## 6. What remains after the DOI

- Ship 14 DOI badge into the lookbook spread, console, estate (Z, on her word).
- services/ visible-header umbrella line (one line, next portfolio pass).
- The white paper PDFs + DOI fills (Section 4).
- The audit of record, in the format of
  `assets/audits/Portfolio_Audit_qaevelyn_github_io_2026-10-26.pdf`, regenerated after
  the fixes deploy — that is the audit's own §5 schedule, not before.

## 7. Paste blocks (only if she applies on her Mac instead of pushing this clone)

Block A — the Ship 14 spread. Insert into `lookbook.html` immediately BEFORE the line
`      <!-- ===== SHIP 13 ===== -->`:

```html
      <!-- ===== SHIP 14 ===== -->
      <div id="ship14" class="spread" data-toc-parent="Tools" data-toc-child="Quartermaster™ · the cargo gate — nothing personal rides">
        <div class="page">
          <h3>Ship 14 — Quartermaster™ (A Mirror of My Becoming™ Tools)</h3>
          <!-- DOI badge lands here when the Zenodo DOI mints — same badge class and format as ships 12/13 -->
          <div class="ship-narrative">The fourteenth ship is the one that checks the cargo. Built the morning the falling-tree question got asked — a refusal only matters if someone hears it — it stands at the gangway of every public repo and inspects everything that tries to ride: keys, tokens, card numbers, Social Security numbers, addresses, anything that would make a stranger dangerous. No machine learning, no confidence scores, no guessing: every refusal cites its rule, its line, and a fixed explanation written once and said the same way every time. Allowances are allowed too — but every one must carry a written reason, and an allowance without a reason stops the gate itself. The free, deterministic answer to the paid scanners, for the one place they don't watch: the commit. AGPL for the fleet and every classroom; commercial license for anyone who wants to ship it inside their walls. Nothing personal rides.</div>
          <p class="orange-chip" style="font-size:0.9rem"><em>No ML · no confidence scores · no guessing · refusal is loud · every allowance carries a written reason · AGPL-3.0 + commercial</em></p>
          <p style="margin-top:1rem;"><a href="https://qaevelyn.github.io/a-mirror-of-my-becoming-ship14-quartermaster/" target="_blank" rel="noopener">view live</a> · <a href="https://github.com/qaevelyn/a-mirror-of-my-becoming-ship14-quartermaster" target="_blank" rel="noopener">github</a></p>
        </div>
        <div class="valley"></div>
        <div class="page">
          <h3>The gate, as it stands</h3>
          <p style="line-height:1.6;">The canon banner of the fourteenth ship: the crate at the gangway with the refusal seal struck across it, and the lens that looks at every crate before it rides. The banner is the ship's public face — the gate itself runs from the repo, deterministic and loud.</p>
          <p style="margin-top:1rem;"><img loading="lazy" src="ship14-quartermaster-public.svg" alt="Ship 14 — Quartermaster™ canon banner: A Mirror of My Becoming™ Tools: Quartermaster™ — the crate with the refusal seal and the inspection lens, the cargo gate — nothing personal rides" data-zoom style="max-width:100%; height:auto; border:1px solid #8b6f3d; display:block; margin:0 auto;"></p>
          <p style="font-size:0.85rem; margin-top:0.5rem;"><em>Canon banner of <a href="https://github.com/qaevelyn/a-mirror-of-my-becoming-ship14-quartermaster" target="_blank" rel="noopener">a-mirror-of-my-becoming-ship14-quartermaster</a> · © 2026-2027 Evelyn Caro — AGPL-3.0 + commercial</em></p>
          <p style="font-size:0.85rem; margin-top:0.5rem;"><em>Paper: in progress, forthcoming — this spread carries the hyperlink when it publishes.</em></p>
        </div>
      </div>
```

(Also copy `download/ship14-quartermaster-public.svg` to the repo root — the spread
image.)

Block B — the manifest entry. In `ships/manifest.json`, inside `"suite"`, immediately
after the `"ship13"` entry's closing brace, add a comma and:

```json
    "ship14": {
      "id": "ship14",
      "number": 14,
      "title": "Ship 14 — Quartermaster™ (A Mirror of My Becoming™ Tools)",
      "status": "built 2026-11-10 — deterministic PII gate; AGPL + commercial license",
      "portfolio": {
        "spread_anchor": "lookbook.html#ship14"
      },
      "lookbook": {
        "h3_title": "Ship 14 — Quartermaster™ (A Mirror of My Becoming™ Tools)",
        "toc_parent": "Tools",
        "toc_child": "Quartermaster™ · the cargo gate — nothing personal rides",
        "narrative": "The fourteenth ship is the one that checks the cargo. Built the morning the falling-tree question got asked — a refusal only matters if someone hears it — it stands at the gangway of every public repo and inspects everything that tries to ride: keys, tokens, card numbers, Social Security numbers, addresses, anything that would make a stranger dangerous. No machine learning, no confidence scores, no guessing: every refusal cites its rule, its line, and a fixed explanation written once and said the same way every time. Allowances are allowed too — but every one must carry a written reason, and an allowance without a reason stops the gate itself. The free, deterministic answer to the paid scanners, for the one place they don't watch: the commit. AGPL for the fleet and every classroom; commercial license for anyone who wants to ship it inside their walls. Nothing personal rides.",
        "spread_anchor": "lookbook.html#ship14",
        "synced": "2026-11-14"
      }
    }
```

After pasting: `python3 -c "import json; json.load(open('ships/manifest.json'))"` must
print nothing (valid JSON).
