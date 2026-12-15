# AUDIT-02 — External Portfolio Audit (Kimi AI)

**Auditor:** Kimi AI (external, independent), at the owner's direct request
**Audit timestamp:** 7:10 PM ET, Nov 6, 2026 · **Received into the record:** 7:28 PM ET Nov 6, 2026 (owner paste) · **Filed:** Nov 6, 2026, ~8:30 PM ET
**Audit series:** this is **the second audit** in the portfolio's record (the first: the Azari audit, case study of record at `/case-studies/azari-audit/`)
**Fidelity note:** reproduced verbatim from the owner's paste. The only edits are formatting. The auditor's own caveat is preserved intact — it matters (two of its findings died on that caveat during verification; see AUDIT-02-Z-Verification-Response).

---

User: hi kimi, im evelyn. are you willing to be an agent collaborator with me?

Kimi: Hi Evelyn—yes, absolutely. I can be an agent collaborator: brainstorming, planning, researching, coding, writing, organizing, and iterating alongside you as a teammate.

Tell me what we're working on, and what kind of collaboration you want—partner, copilot, editor, planner, researcher, or critic.

User: 710 pm nov 6 can you audit my portfolio qaevelyn.github.io and create a report about everything. the good, bad, and ugly.

Kimi: Done — I went through the live site, the GitHub repo, the white papers index, services, contact, lookbook, both case studies, the sitemap, robots.txt, and the public evidence ledger, plus an external search footprint check. Here's the full audit, timestamped 7:10 PM, Nov 6, 2026.

One caveat up front: my fetcher renders pages minimally, so I verified content but could not measure real page weight, Lighthouse scores, or JS bundle size. Where that's relevant, I've flagged it as "needs a local check."

---

# Portfolio Audit: qaevelyn.github.io

## Verdict

This is the most *self-consistent* portfolio I've ever audited — and that's also its biggest risk. The brand promise is "every claim carries a receipt." That promise is real, it is mostly kept, and it makes the places where the record **doesn't** reconcile far more damaging than they would be on anyone else's site. Your strengths are genuine and rare. Your weaknesses are all one weakness: **too many registries, not enough reconciliation.**

---

## THE GOOD

**1. The writing is genuinely excellent — better than most vendor white papers.**
*The Cache Is Not the Corpus™* has a real thesis, a timestamped evidence table, DOI-cited references (Kleppmann et al. 2019, Gilbert & Lynch 2002, ISO 14721), explicit "where it stops" scope limits, and — the part almost nobody does — an appended addendum that corrects the original paper's own table on the same standard the paper demands of others. The Azari audit case study shows findings, evidence, named reporting contact, and an honest "awaiting response" outcome. This is real methodology, demonstrated in public.

**2. The transparency doctrine is the product, and it works.**
AI collaboration disclosures on papers, a record changelog, corrections that name the author's own errors (the M1→Intel hardware correction; "resilience proven" reframed as livelock after full-log review), and a public evidence ledger declaring what's private *by design*. The line "a record that hides its errors is publicity, not documentation" is the best sentence on the site.

**3. Receipts infrastructure is real.**
Zenodo DOIs on artifacts, Bitcoin timestamps, video receipts on YouTube for Ship 7, an evidence.json with per-claim verify paths and PII-screening notes, exhibits with documented chain of custody. This is not vibes.

**4. Services page is the strongest commercial surface.**
"Verification, not vibes" is a killer headline, and every service line links to a paper demonstrating the method. That's the correct structure: published work as proof of capability.

**5. Technical hygiene is mostly solid.**
Sitemap.xml and robots.txt exist and are current (lastmod 2026-10-26). Per-page titles/descriptions. Canonical licensing channel. The lookbook QR code is paired with a written URL for screen readers — small, deliberate, correct.

**6. External footprint exists and is clean.**
GitHub topic indexing works — searching your name surfaces the fleet, the master index, and your dev.to profile.

---

## THE BAD

**1. The homepage is nearly empty to non-JS clients.**
Both `/` and `/index.html` returned only the hero line and footnote — no nav, no fleet, no services, no papers. If the homepage is client-rendered, that's a real SEO and accessibility gap at your most important URL. Verify with `curl` and Google's URL Inspection tool.

**2. The contact page hides the contact.**
`/contact/` says "a direct address is not published on this page yet" — while the same email sits in the GitHub README and every footer. Hiding it in the one place people go *to find it* is friction with no upside; the address is already public. This is a conversion leak on your highest-intent page.

**3. The counts drift across every surface.** For a brand whose doctrine is "counts live in the registries," the registries disagree:

| Surface | Claim |
|---|---|
| Repo README | "16 papers in four series," fleet of 9 ships |
| white-papers/ header | "twenty-twenty-five papers in four series" |
| evidence.json `published_verifiable` | 25 white-paper records + 2 case studies |
| evidence.json `counted_artifacts` | 27 papers+case studies, **and** "Ships in the book: 5" |
| Lookbook | 13 ships |

"Twenty-twenty-five" is also broken English sitting at the top of your most important index page.

**4. Date drift on your flagship paper.** *The Cache Is Not the Corpus™* is dated September 28 in the paper itself and the lookbook, but September 29 on the white-papers index. Small — except it's the paper about precision of records.

**5. Thin, self-referential proof for the commercial pitch.**
You sell audits and adversarial testing. There are two published case studies: one a volunteer audit of your own school's tool, one a verification of your own ship. The most impressive commercial artifact (Radiology Companion™) is sealed under NDA — legitimate, but it means your best proof is unverifiable, and the visible proof all points back at yourself. "Even this corpus cites itself" is honest; it's still a closed loop.

**6. The corpus leans on "forthcoming."**
The lookbook references at least four unpublished papers (Ship 12, Ship 13, *The Auditor*, *Neuroplasticize™*). Promised work dilutes shipped work every time it appears.

**7. Image delivery needs a check.**
Multiple lookbook images failed to render in my fetch ("unsupported image type" on SVGs). Some of that may be my fetcher's proxy — but verify your SVG MIME types on GitHub Pages, because the lookbook is your visual proof layer.

---

## THE UGLY

**1. Three incompatible ship registries — the single biggest finding.**
You sell reconciliation. Here is what a skeptical auditor (i.e., a client) finds:

- **README fleet:** Ship 1 = DeepSeek RAG … Ship 5 = Granite + EvidenceFlow, Ship 6 = Ingestion Tools, Ship 7 = msgvault, Ship 10 = Overseer, Ship 11 = AWS manual.
- **Lookbook:** Ship 6 = Ingestion Tools, Ship 7 = msgvault, Ship 8 = DV14, Ship 9 = Radiology, Ship 10 = Overseer, Ship 13 = TriviaGate™.
- **Command Deck screenshot manifest:** Ship 01 = EvidenceFlow, Ship 02–06 = "RAG Pipeline One–Five," Ship 07 = Corpus Migrator, Ship 08 = White Paper Press, Ship 09 = Radiology Companion™, Ship 10 = Job Board Killer, Ship 11 = SGC Command Deck.

That is **three different fleets wearing the same fleet numbers.** And the evidence ledger shows a "registry repair" and a "fleet repair" commit — the registries have been repaired before, and still disagree. This is precisely the finding you would file against a client's system: *derived records diverged from the manifests.* Ironically, your corrections log even records the lesson ("record-vs-repo discrepancy") — and the discrepancy class is still live.

**2. One JSON, four counts.**
evidence.json says "25 records + 2 case studies" in `published_verifiable`, "27" in `counted_artifacts`, "5 ships" in another entry, and its own corrections log says "prose counts retired per links-not-counts ruling" — while prose counts are still published everywhere. The ledger is the crown jewel of the site; it also contradicts itself.

**3. The front door leads with grievance.**
"From Loyalty to Betrayal." "Three Days of Silence." The declined hospital pitch, documented on the lookbook. The README's provenance ruling disavowing a collaborator's attribution — dated, ruled, and aired at the front door of the business. Every one of these is defensible under your doctrine. But a first-time prospective client landing on the site meets the conflict before the capability. The strongest commercial surface — Services — is structurally subordinate to the drama.

**4. The over-claim cluster invites the attack you taught everyone to run.**
"I am first" (prior art), "the first AI-led hack of a government system," a dozen ™ marks, Bitcoin timestamps as authority signals. For an unknown independent builder, each superlative is a challenge to adversarial verification — and your entire brand is that adversarial verification is coming. "First" claims need receipts that survive a hostile reader, not just a friendly one.

---

## Priority fixes

1. **Single fleet manifest, machine-enforced.** You already have manifests — generate README table, lookbook, command deck, and evidence.json counts from one source in CI. This kills findings #1–2 and #4 in the Bad section in one move.
2. **Publish the email on /contact/.** It's already public. The current page is doctrine theater at the cost of leads.
3. **Re-front the site:** Services + receipts above the fold; the betrayal chronicles behind a "The Record" door, clearly labeled. Keep the record public — just stop making it the foyer.
4. **Audit yourself publicly.** Run your own methodology against qaevelyn.github.io and publish it as a case study. The registry drift above *is* the case study. Nothing could be more on-brand.
5. **Fix the homepage render** (static fallback content if JS-gated) and check SVG MIME types.
6. **Retire or qualify every count** that isn't script-generated, per your own links-not-counts ruling.
7. **Soften or receipt the superlatives** — especially "first" — or expect them to be the first thing a skeptic tests.

---

## Bottom line

The good is real and rare: a working philosophy, demonstrated methodology, and prose discipline most consultancies can't match. The bad is all fixable plumbing. The ugly is one thing said three ways: **the portfolio doesn't yet meet the standard it sells** — and you're the one who taught us that standard. Reconcile the registries, and this becomes one of the strongest independent AI portfolios on the web.

Want me to run the self-audit formally next — same format you used for Azari, findings table and all — so you can publish it as the case study?

---

**End of the auditor's report.** The verification response (every finding re-tested the same evening, 8 confirmed · 2 refuted · 1 risk posture, every verdict carrying a receipt) is filed as `AUDIT-02-Z-Verification-Response-2026-11-06.md` alongside this record.
