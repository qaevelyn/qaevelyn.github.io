# COMPUTE BADGE DEBRIEF — AWS SKILL BUILDER — ATTEMPT #1
# Evelyn Caro | Attempted Nov 8, 2026, 4:00 AM EST | File: ccp-compute-badge-debrief-2026-11-08.md
# Companion file to CCP_prep_log.md — logged as a DOMAIN PROBE, not a seventh full-length take.
# Privacy rule (standing): scores may be shared; item text never does. This file carries rules, not questions.
# Lane discipline: fleet-lane receipts from the same night (portfolio/ship12 repairs, blue stamp absorption) live in the fleet record, not here.

## THE RECEIPT

| Field | Value |
|---|---|
| Instrument | AWS Skill Builder — Compute Knowledge Badge Assessment (60 items, single + multi-select) |
| Attempt | #1 — first and only on record |
| When | Nov 8, 2026, 4:00 AM EST |
| Score | 63% — 38 correct / 22 incorrect / 0 skipped — FAIL vs the 70% bar |
| Bar | 42/60 = 70% → four short |
| Clock | 46m06s answering · 47m51s wall clock · avg 46 s/question |
| Sinkholes | Q18 6m16s (13.5% of the exam on one item) · Q2 2m36s · Q27 1m45s |
| Fatigue / confusion | NOT LOGGED for this take — backfill on owner word (registry field owed) |

## INSTRUMENT CAVEAT — WHERE THIS PLOTS

This is NOT take #7 on the six-take bar. Different instrument (Skill Builder, 60 items), different scope (compute domain only, not full CLF-C02 breadth). It does not plot against the 80% stamp bar, and 63% here is not comparable to 76.67% on PE2 attempt 2. Logged beside the ledger as a compute-domain probe taken inside the voucher window (Nov 24–Dec 3; credits expire Dec 3). The badge itself gates nothing — it is a diagnostic, zero stakes.

Standing readiness bar unchanged: three consecutive 80%+ runs, every domain 70%+, zero repeat misses. Compute is a heavyweight CLF-C02 domain, so a 63% compute signal earns the drill list below — nothing more, nothing less.

## WHAT THE EXPORT GIVES AND DOESN'T

The overview export shows all 60 questions and options but marks NO per-item correctness ("Answered" only). The review screen has an answer-status filter — set it to incorrect, read the 22 item numbers, diff them against the key below. The moment the 22 are named, the drill section becomes a named-item repair list.

## THE KEY — 60 WITH THE REAL RULES

Family tags: N = Nitro · G = Graviton/AI silicon · C = capacity & pricing · L = Lambda/serverless/dev · O = EC2 ops & troubleshooting · T = tools/misc
* = two-way read — see THE THREE STARS before trusting the letter.

| Q | Key | The real rule (encode this, not the letter) | Fam |
|---|-----|---------------------------------------------|-----|
| 1 | D | estimate before you buy = Pricing Calculator; Explorer = history, Budgets = alerts | C |
| 2 | D | Inferentia = inference acceleration — better performance/cost for inference | G |
| 3 | D | Graviton = better price-performance for cloud workloads | G |
| 4 | D | short guaranteed-capacity window, no term → On-Demand Capacity Reservation, create before / cancel after | C |
| 5 | C | managed service = AWS operates it | T |
| 6 | C | unpredictable spikes → Auto Scaling target tracking; Spot for non-critical components | C |
| 7 | B | instance-store root volume can't stop→resize; resize requires EBS-backed | O |
| 8 | A+D* | command-line deploy to EB: AWS Tools for PowerShell + AWS CLI; SDK = in-app, CDK = IaC, dotnet CLI = build | L |
| 9 | D | CloudWatch metrics identify WHICH function; CloudWatch Logs explain WHY; X-Ray traces | L |
| 10 | C+D | low-cost object storage = S3; quick retrieval of non-relational data = DynamoDB | L |
| 11 | B | EC2 Capacity Manager tracks On-Demand, Spot, AND Capacity Reservations | C |
| 12 | C | port 22 + restricted source IPs + key pair — never password, never 0.0.0.0/0 | O |
| 13 | D | structured method: console output → instance logs → EC2 Serial Console | O |
| 14 | A | 30% CPU / 25% memory = oversized → downsize within the same family | C |
| 15 | A | "without managing any servers" → Lambda | L |
| 16 | C | security-by-offload = Nitro Security Chip (AWS Nitro page wording, verified 2026-11-08) | N |
| 17 | A | AI chips = specialized instances for training OR inference | G |
| 18 | D | confidential computing = data encrypted IN USE — while processed in memory | N |
| 19 | A | Capacity Manager = optimize capacity usage across regions and accounts | C |
| 20 | A | Lambda is back-end only; the game client runs on the player's machine | L |
| 21 | C | ISV business benefit of Graviton = lower cost of goods sold | G |
| 22 | A | EC2 evolution = per-second billing, 60-second minimum (since Oct 2017) | O |
| 23 | A | network troubleshooting = systematic: isolate variables, test components, validate SGs | O |
| 24 | A | GPU parallel processing → accelerated computing family | O |
| 25 | D | virtualization functions offloaded to dedicated hardware = the Nitro benefit statement | N |
| 26 | C | serverless cost advantage = pay-per-value, zero idle cost | C |
| 27 | D | price-performance = perf ÷ price: (1.10 / 0.78 − 1) = +41% | G |
| 28 | C | protect model IP in customer environments → Nitro Enclaves | N |
| 29 | A | tens of thousands of low-latency random IOPS on local storage → i3 | O |
| 30 | A | trace requests through distributed components → X-Ray | O |
| 31 | D | Batch default arms = auto-select cost-effective instance types across families | T |
| 32 | B* | compliance + host visibility → Dedicated Hosts w/ reservation; plain single-tenancy → Dedicated Instances | C |
| 33 | B | long-term savings = recurring right-sizing off Compute Optimizer recommendations | C |
| 34 | A | known daily peaks → scheduled scaling on On-Demand; RI-for-max pays all night | C |
| 35 | D | C5/2017: Dom0 eliminated → lightweight KVM-based hypervisor + Nitro Cards | N |
| 36 | D | CPU bottleneck → examine vCPU configuration | O |
| 37 | C | Graviton for ISVs running AI = better price performance | G |
| 38 | D | Graviton primary business benefit = better price-performance ratio | G |
| 39 | B | high I/O, minimal latency = Nitro Cards accelerate network/storage I/O | N |
| 40 | C* | architecture compatibility first (x86→Graviton breaks builds), then utilization-based right-sizing | O |
| 41 | B | under-utilized ephemeral workloads → CPUUtilization | O |
| 42 | B | Trainium = machine learning training; Inferentia = inference | G |
| 43 | D | 3-year steady predictable → Reserved Instances, 3-year term | C |
| 44 | D | all new EC2 instance types Nitro-based since 2018 | N |
| 45 | D | running and managing Docker containers = Amazon ECS; Fargate = launch type | L |
| 46 | D | testability = separate business logic from Lambda-specific code | L |
| 47 | C | Nitro Enclaves = isolated compute environments, own CPU and memory allocation | N |
| 48 | A | observability = correlate metrics + logs + traces to find precursors | O |
| 49 | C | Trainium/Inferentia purpose = efficiency and cost-effectiveness of AI workloads | G |
| 50 | D | even AWS admins locked out = hypervisor functions offloaded to dedicated hardware | N |
| 51 | C | high-performance GPUs → P3 instances | O |
| 52 | B | EB dev database = RDS added to the environment + environment properties for connection info | L |
| 53 | A | execution role + IAM policy scoped to SPECIFIC tables = least privilege | L |
| 54 | A+C+E | serverless: high availability, no server provisioning, reduced time to market (B/D/F are anti-features) | L |
| 55 | A+B | EC2 architectures = ARM + x86; nothing else on the menu | O |
| 56 | A | CDK logical ID stability → regression tests | L |
| 57 | C | run locally + IaC + package/deploy + rollback → AWS SAM | L |
| 58 | A | org-wide invoke → resource policy, Principal *, condition aws:PrincipalOrgID | L |
| 59 | D | commit to $/hour rather than instance types → Savings Plans | C |
| 60 | D | low latency + predictable start-up → Provisioned Concurrency (pre-initialized environments) | L |

## THE THREE STARS — TWO-WAY READS

Real rule regardless of which letter the official key wants:

1. **Q8** — .NET on Elastic Beanstalk, deploy via command line (select two). Primary call: A+D (AWS Tools for PowerShell + AWS CLI). The rule: "command-line deploy tools for EB" — PowerShell Tools and AWS CLI both qualify; the SDK runs inside the app, CDK is IaC, the bare .NET CLI builds but doesn't deploy. Alternate call: C+D if the course taught dotnet-CLI tooling. The rule survives either letter.
2. **Q32** — 3 years, cannot be interrupted, dedicated hardware for compliance. Primary call: B (Dedicated Hosts + 3-year reservation). The rule: "compliance language + visibility into the physical host → Dedicated Hosts; plain single-tenancy → Dedicated Instances." Alternate: A if the key wanted the lighter tenancy.
3. **Q40** — migrating to newer instance types, optimize cost, keep performance. Primary call: C (architecture compatibility). The rule: "architecture compatibility first (x86→Graviton breaks builds), then right-size on utilization data (Compute Optimizer)." Alternate: D if the key reads the stem as pure right-sizing.

## WHERE THE 22 LIVE — THE GRAVITY MAP

These blocks are the exam's gravity — the 22 are hiding in whichever of these isn't welded yet. The diff names them.

| Block | Items | Count | The one fact that covers it |
|---|---|---|---|
| Nitro | 16, 18, 25, 28, 35, 39, 44, 47, 50 | 9 | offload to dedicated hardware = performance + security · Security Chip = security-by-offload · Cards = I/O acceleration · Hypervisor = lightweight KVM, memory/CPU allocation · Enclaves = isolated compute for sensitive code · Dom0 died at C5/2017 · all new types since 2018 |
| Graviton / AI silicon | 2, 3, 17, 21, 27, 37, 38, 42, 49 | 9 | better price-performance · Trainium TRAINS / Inferentia INFERS · ISV → lower COGS · c5→c6g math = (1.10/0.78 − 1) = +41% |
| Capacity & pricing | 1, 4, 6, 11, 14, 19, 26, 32, 33, 34, 43, 59 | 12 | the ladder: steady 1–3 yr → RI · $/hour commitment → Savings Plans · short guaranteed bursts → OCR (create/cancel) · known peaks → scheduled scaling · unpredictable peaks → target-tracking ASG · interruptible → Spot · Capacity Manager = usage across regions/accounts |
| Lambda / serverless / dev | 8, 9, 10, 15, 20, 45, 46, 52, 53, 54, 56, 57, 58, 60 | 14 | Lambda is back-end only · business logic separate from handler · Provisioned Concurrency = warm predictable start, Reserved Concurrency = cap · X-Ray traces, CW metrics find which, CW Logs say why · ECS manages Docker, Fargate is a launch type · execution role + table-scoped policy = least privilege · resource policy + aws:PrincipalOrgID = org-wide invoke |
| EC2 ops & misc | 5, 7, 12, 13, 22, 23, 24, 29, 30, 31, 36, 40, 41, 48, 51, 55 | 16 | systematic troubleshooting (console output → logs → Serial Console) · observability = correlate metrics+logs+traces · per-second billing since Oct 2017 (min 60s) · i3 = local low-latency IOPS · P3 = GPUs · port 22 + key pair + restricted CIDR · architectures = ARM + x86 |

Two facts — Nitro-offload and Trainium/Inferentia — cover ~14 items between them. That is where a four-point gap dies.

## DRILL ADDITIONS (feed the standing drill list — they join, they don't replace)

| # | Drill | Trigger cue | Exit standard |
|---|---|---|---|
| 1 | Nitro discrimination: Security Chip vs Cards vs Hypervisor vs Enclaves | "improved security… offloaded" → Security Chip · "low-latency I/O" → Cards · "isolated compute, own CPU/memory" → Enclaves · "manages memory and CPU" → Hypervisor | one cold pass, rule words, no letters |
| 2 | Trainium/Inferentia split + the +41% math pattern | "training vs inference" · price-performance = perf ÷ price | cold, one word each; recompute the 41% once |
| 3 | Capacity ladder, fifth handle: On-Demand Capacity Reservations | "guaranteed capacity for a short window" → create before, cancel after, no term | extends the four pricing models already cold from Pillar 2 |
| 4 | Lambda concurrency pair | "predictable start-up / low latency" → Provisioned · "limit / max concurrency" → Reserved | cold pair, both directions |
| 5 | X-Ray / CloudWatch split | "trace requests through components" → X-Ray · "identify which failed / why" → CW metrics + Logs | cold |

## PACING CARD (applies to any timed instrument, standing)

- Mock 1 class pace held ~30 s/q; this badge averaged 46 s/q with one 6m16s sinkhole.
- 90-second cap on any single item → flag → return. Q18 alone consumed more time than the entire four-question margin.
- The four-step card stands unchanged: strip the story, signal before options, predict first, check the question's last word.
- Multi-select discipline (4 items here: 8, 10, 54, 55): eliminate first, verify each pick independently — never as a bundle.

## RETAKE DISCIPLINE

Standing next-exam rule (canvas repair list): never retake a seen draw and dress it as a fresh stat. If a badge retake happens, log it as a DRILL ARTIFACT, not a take — same instrument, seen items, weakest stat on record if plotted. Four short of the bar is a drill-list problem; the drill list above is the response, not a same-day rematch.

## WHAT THIS DOES NOT MEASURE

Recall transfer on fresh CLF-C02 items outside the compute domain; the six-take trajectory vs the 80% stamp bar; voucher-window stakes (Nov 24–Dec 3 window, credits expire Dec 3 — unchanged). It measures exactly one thing: a compute-domain probe, taken at 4 AM, 63%, with the key and drills now on file. The 22-item diff on the review screen is the next receipt this file is waiting for.
