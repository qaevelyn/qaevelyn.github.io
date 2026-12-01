# CCP Instrument Comparison — Rev 4 (PE3 attempt 1 entry)

2026-11-05 · built on the owner's word, 3:10 PM EST ("add this test to the chart … can you add this to the report as well") · sources: the PE3a1 results paste (`upload/Pasted Content_1793908021691.txt` → parsed by `scripts/ccp_pe3a1_parse_2026-11-05.py`, output `scripts/pe3a1_misses.json`), Rev 3 on disk (`upload/ccp-instrument-comparison-2026-11-01.md`), chart v2 cut same day (`download/ccp-bar-graph-seven-takes-2026-11-05.png`, sha256 1f4b442530c8d57bca084cced6983c709bebac6999ff8764d06e08d90f966cc9)

---

## The number against three bars

**PE3 attempt 1 (Canvas 90, unseen first draw): 72/90 = 80.00% · 38:08 of 90:00 · unlimited attempts, highest kept.**

| bar | value | source | verdict |
|---|---|---|---|
| pass bar (33/65) | 50.8% | ClassMarker baseline 10-23 | **+29.2 above** |
| beat line (34/65) | 52.3% | her rule | above |
| **teachers' readiness bar** | **80.0% on PD practice exams** | 9:26 meeting 11-02, on record | **MET — exactly, on an unseen first draw, five days before the Nov 12 line** |

Rev 3 measured the gap at 16 questions (56 → 72 on the 90-bank) and said retakes can't prove transfer. Today a bank she had never seen landed exactly 72/90. The bricks moved to a fresh draw — that is the transfer evidence.

## Instrument table (no cross-bank equating — percentages are directional only)

| instrument | bank | score | % | clock |
|---|---|---|---|---|
| ClassMarker (Christopher's 65) | 65 | 33/65 | 50.8% | 33:06 |
| Z drill packs F–G | 10 | 9/10 | 90% | — (labeled drill) |
| PE5 — "Qualification Exam 1" (Canvas 70) | 70 | 51/70 | 72.86% | 28:21 |
| PE2 (Canvas 90) attempt 1 | 90 | 56/90 | 62.22% | 42:34 |
| PE2 attempt 2 (same bank) | 90 | 69/90 | 76.67% | 39:42 |
| **PE3 attempt 1 (Canvas 90)** | **90** | **72/90** | **80.00%** | **38:08 — fastest full-90 run on file** |

Seen-bank baseline pair (chart series, Aug 24): PE1 attempt 1 **48.15%** · PE1 attempt 2 **60.00%** — unchanged. PE1a1's exact bank size is not re-derivable from today's paste; the canonical 48.15% figure is used throughout.

## Format split — MA is the new watch item

| format | right/total | % |
|---|---|---|
| Multiple Choice | 56/63 | 88.9% |
| Multiple Answer | 16/27 | 59.3% |

MA history: PE5 18/22 (81.8%) · PE2a1 11/22 (50.0%) · PE2a2 10/14 (71.4%) · PE3a1 16/27 (59.3%). Today's MA misses are concentrated in **enumeration faces** (pick-all over service families: automation tools, compute services, free services, account-activity tools, VPC components, EC2 advantages). Rev 3's verdict "faces bleed, format doesn't" gets an amendment: enumeration-type MA is a real skill surface. The fix is already in the method — eliminate first, then verify each pick independently (the pairing drill rule) — it needs reps, not content.

## Where the 18 misses went (18 = 7 MC + 11 MA)

Territory split (approximate, manual classification): **Tech 8 · Billing 4 · Concepts 3 · Security 3.**

### Chronic families — second consecutive exam leaking

- **Trusted Advisor — 0/2 again (Q7, Q20, both MA).** Held halves: cost-recommendations (Q20), Cost optimization (Q7). Missed: the security-best-practices face and the detects-vulnerabilities-from-permissions face; picked identifies-software-vulnerabilities both times. The checks' content is known — the "which face belongs to TA" reflex is not automatic. Same prescription as Rev 3, now at higher priority: brick it.
- **Consolidated billing — Q88.** Missed "paying accounts are independent", selected "across organizations". MC forms (Q48/Q49) held. Second consecutive exam. The Rev 3 brick rule applies again: memorize the exact noun, not the idea.

### Brick scorecard (Rev 3's six bricks vs today's draw)

| # | brick | today |
|---|---|---|
| 1 | patching / shared responsibility | **HELD — 5/5 sweep (Q14, Q18, Q27, Q45, Q76). The family that flip-flopped 5→2 on Nov 2 went perfect.** |
| 2 | IaC family trio | PARTIAL — CloudFormation held (Q8); **OpsWorks missed** (picked QuickSight). |
| 3 | calculator pair | LEAK — **TCO missed (Q62)**: picked "OS administration", correct "data center security" (the on-premises side being left). SMC not drawn. |
| 4 | capex→opex exact phrase | NOT DRAWN — no leak recorded. |
| 5 | Storage Gateway = hybrid protocols | NOT DRAWN — no leak recorded. |
| 6 | support one-liners (TAM/Concierge) | HELD — no support-plan misses on this bank. |

### Same-exam flips (the fact is in; retrieval failed once)

- S3 static website — Q29 wrong (chose Route 53) vs Q67 right.
- Managed-services benefit — Q54 wrong (chose "no need to optimize instances") vs Q13 right.
- Elasticity — Q6 wrong (chose High availability) vs Q21/Q72/Q86 right.

### Singles (one line each, from the receipted paste)

EC2 pricing discriminator (Q4: once-a-year, 24-hour, uninterruptible → **On-Demand**, not Reserved) · Quick Starts (Q28, chose CodeCommit) · SQS FIFO (Q32, chose SNS) · free services (Q36: **CloudFormation is free**; picked SNS) · compute enumeration (Q37: **ECS**; picked CodeDeploy) · account-activity tools (Q40: **CloudWatch**; picked CloudHSM) · IAM password-policy minimum length (Q46, companion to least-privilege) · VPC components (Q53: **Internet gateways**; picked Access key) · migration help (Q58: **Professional Services + APN partner**) · EC2 six advantages (Q78: **Elastic + Inexpensive**; picked 99.999% SLA + fault tolerance).

## Heal ledger update

| family | history | today | status |
|---|---|---|---|
| shared responsibility / patching | PE1–PE2 chronic, 5 misses on PE2a1 | 5/5 sweep (Q14, Q18, Q27, Q45, Q76) | **SETTLED** |
| cost allocation tags | PE1 0/2 → PE5 guess-right → PE2a1 clean (3rd draw) | not drawn | HEALED (stands) |
| Trusted Advisor | PE1 0/2 → PE5 2/2 → PE2a1 partial | **0/2 (Q7, Q20)** | NOT SETTLED — 2nd consecutive exam |
| consolidated billing | PE1 held → PE2 stable | Q88 leak (MC forms held) | NOT SETTLED — 2nd consecutive exam |
| monitoring/audit | PE2 6/6 | Q40 leak (CloudWatch missed, CloudTrail held) | PARTIAL — 1 leak |
| cost tags by department | PE2 Q85 ✓ | not drawn | holds |
| hybrid storage (Storage Gateway) | chronic through PE2 | not drawn | no new data |
| calculator lane (SMC/TCO) | PE2 3 misses, bricked | **TCO Q62 leak** | re-opened — 1 miss |
| IaC family | PE2 2 misses, bricked | OpsWorks leak (Q8), CloudFormation held | PARTIAL |
| MA enumeration faces | new surface named today | 11 MA misses, mostly enumeration | NEW WATCH ITEM |

## Stats (script-computed)

- Wilson 95% for 72/90: **70.6% – 87.0%** — the interval straddles the bar. 80.0 is inside it, not above it.
- One-sided z: vs PE5 first-draw p=0.144 · vs PE2a2 retake p=0.294 · vs Aug floor p<0.001 · vs ClassMarker baseline p<0.001.
- Honest reading: the top three takes (PE5 72.86, PE2a2 76.67, PE3a1 80.00) are statistically one league. The threshold is **met**; the **margin** is the next target — 72/90 is exactly on the line with zero questions spare, and one more right answer (≥73/90 = 81.1%) starts clearing it. The Aug-floor → today walk remains the significant fact.

## Clock

38:08 = **42.3%** of the 90-minute window · **25.4 s/question** · fastest full-90 run on file (prior best 39:42). Endurance is no longer the question — every recent full run finishes under half the clock. The real exam is still a fixed 90 minutes: keep the deliberate half-time checkpoint (≈ Q45 on a 90-bank) on every remaining sit, per Rev 3.

## Ladder position (what today buys)

- **Stamp bar MET Thursday Nov 5 — five days early**, on the strongest evidentiary form in the ladder (unseen first draw).
- Protocol checkpoints Nov 7–8 (three consecutive 80%+ runs, every domain 70%+, zero repeat misses): **run 1 of 3 banked today.** "Zero repeat misses" means the two chronic leaks — Trusted Advisor and consolidated billing — must close before a checkpoint sit counts.
- **Mock #2 is still armed** (Canvas 65 items, target 45/65 = 69%) — today's PE3 was the 90-item PE bank, not Mock #2. Sequencing (tonight vs after tomorrow's review with Christopher, deferred to Nov 6 per his 2:47 PM DM) is the owner's call.
- The single-use AWS 20-question diagnostic stays reserved for Nov 8–9 — first take is the only real data.
- PD retakes per Roberto's stated rule ("take them multiple times until you score high") satisfy their bar; fresh banks are what make the number transfer. Both uses declared, as in Rev 3.

## Honest limits

- **80.0 sits exactly ON the bar — met, not cleared.** No margin language until a run lands ≥73/90.
- MA 59.3% is a new watch item; two of the top three takes still leak MA sets.
- Banks differ (65/70/90) — no cross-bank equating; percentages directional.
- Miss classification is manual and approximate; MA second picks may carry render ambiguity — receipted picks only, nothing inferred.
- PE1a1's bank size is not on file; the canonical 48.15% figure is used; the floor comparison (p<0.001) is insensitive to the reconstruction.
- Conditions (noise, interruptions) not declared for today's sit.
- The checkpoint runs Nov 7–8 may be same-bank retakes — retake inflation applies to those numbers, both uses declared per the teachers' own stated rule.

## Receipt integrity

Per the 10-31 rule: what goes to the program states only what the recipients can verify (score, bank, clock, date). The miss map, bricks, and heal ledger above are the owner's private records — item text never leaves the lane.

## Sources

- PE3a1 results paste: `upload/Pasted Content_1793908021691.txt` (parser: `scripts/ccp_pe3a1_parse_2026-11-05.py`; output: `scripts/pe3a1_misses.json`)
- Rev 3 on disk: `upload/ccp-instrument-comparison-2026-11-01.md` (structure, brick playbook, heal ledger conventions carried forward)
- Chart v2: `download/ccp-bar-graph-seven-takes-2026-11-05.png` (sha256 1f4b442530c8d57bca084cced6983c709bebac6999ff8764d06e08d90f966cc9)
- Teachers' bar + protocol: `download/breakout-room-transcript-2026-11-02.md` (citation carried from Rev 3)
