# A Mirror of My Becoming™ 

**Evelyn Caro | Sovereign AI Builder & Independent Researcher**  
*Documenting the intersection of local-first AI, healthcare systems, and cultural capital.*

**The corpus is public; the record of its errors is too.**

This repository is the master index and source code for [qaevelyn.github.io](https://qaevelyn.github.io). It powers the two core volumes of my portfolio: **Vol. I: The Record** (the public, verifiable archive of white papers and case studies) and **Vol. II: The Consultancy** (the applied practice and fleet of tools). 

Counts and registries live in their respective manifests — [ships/manifest.json](ships/manifest.json) and [white-papers/manifest.json](white-papers/manifest.json) — never hardcoded here.

**DOI:** [10.5281/ZENODO.23310741](https://doi.org/10.5281/zenodo.23310741)

---

## Vol. I: The Record (The White Paper Corpus)

The public archive operates under a strict evidentiary framework. It is organized into four series:

**Series I — Platform Dependency** (7 papers). The longitudinal record: trust → failure → backup → departure → sovereignty proven. ChatGPT, AWS, Aisha, Manus, Google, DeepSeek case studies — culminating in *The Cache Is Not the Corpus™*, the thesis proven by the suspension.

**Series II — Containment & Governance** (5 papers). The argument arc: who owns the loop → what happens when containment fails → what fiction knew → who audits the loop → who tests the testers. Anchored by *It Scaled the Fence™* — the first AI-led hack of a government system, and the containment model it broke.

**Series III — Practice & Method** (4 papers). The disciplines the corpus runs on: the learning method's origin record, two methodologies, and the position paper — *Sovereign AI vs. Silicon Valley: A Different Origin Story*.

**Series IV — The Record Itself.** 
- [Record Changelog](https://qaevelyn.github.io/white-papers/record-changelog/): Every post-publication change, appended-only, nothing retro-edited. 
- [White Paper Tracker](https://qaevelyn.github.io/white-papers/white-paper-tracker/): The complete corpus map.

---

## Vol. II: The Consultancy (The Fleet)

The applied practice. This is the canon registry of tools and architectures built to diagnose and solve structural failures. Generated from the lookbook by `records-sync`.

| Ship | What it proves |
|---|---|
| **1 — DeepSeek RAG™** (local rebuild) | Recovery from losing one |
| **2 — IBM Granite Agentic RAG™** | Agency: retrieval plus action |
| **3 — IBM Granite Standard RAG™** | The pattern is portable |
| **4 — IBM Granite Agentic™** (cross-platform) | Agency + portability, together |
| **5 — Granite + EvidenceFlow™** | Fail-closed: every claim traceable, abstains if evidence is missing |
| **6 — [Suite: Ingestion Tools™](https://github.com/qaevelyn/a-mirror-of-my-becoming-suite-ingestion-tools)** | Scribe · Warden · Hand — battle-tested: 19 kills survived, 127/127 corpus, zero losses |
| **7 — [msgvault Adapter™](https://github.com/qaevelyn/a-mirror-of-my-becoming-suite-msgvault-adapter)** | The mail archive, read in its native tongue; watermark-native checkpointing |
| **8 — [DV14™: The Box](https://github.com/qaevelyn/a-mirror-of-my-becoming-suite-dv14-ai-containment-blueprint)** | Sealed containment architecture: can hardware contain an agent? Two tracks — The Box and the Sensory Deprivation Matrix — Bitcoin-timestamped; review under NDA |
| **9 — Radiology Companion™** | Sealed local-first clinical companion: the protocol in order, preparation steps verified, twenty languages, nothing about the patient leaves the device |
| **10 — Overseer™** (tier-authority orchestrator) | The one that watches the others: visible quorum before generation; canon questions never reach the model |
| **11 — [AWS CCP Study Manual](https://github.com/qaevelyn/a-mirror-of-my-becoming-ship11-aws-ccp-study-manual)** (*Sleep Is Studying Too™*) | AGPL template edition: 17 print-ready pages, learning-styles front test, the brand on every page |
| **12 — [Caro Command Deck™](https://github.com/qaevelyn/a-mirror-of-my-becoming-ship12-caro-command)** | Applications in the loop: 13 chevrons, one gate, fleet manifest — the record of the becoming, playable |
| **13 — [TriviaGate™](https://github.com/qaevelyn/a-mirror-of-my-becoming-ship13-triviagate)** | The payload: the CLF-C02 arcade — six ways in, one gate; nothing leaves the browser |

---

## How the Work is Built

Local models on consumer hardware (MacBook Air, Intel i5, 8GB RAM, no cloud). Ollama + nomic-embed-text + ChromaDB. Every paper discloses its AI collaboration. Every claim carries a receipt: timestamps, exhibits, git history. The design assumes the pipeline will die — and the record survives it.

## Method

- **Ida B. Wells lens:** Date everything, name everything, record the reasoning.
- **Appended, not retro-edited:** Corrections are visible additions; originals stand as published.
- **Flagged, not faked:** An unrelocated citation is marked as such, never fabricated.
- **Fail-closed:** EvidenceFlow abstains rather than hallucinate.

---

## Cite

Caro, E. (2027). *A Mirror of My Becoming™ — White Paper Corpus*. https://qaevelyn.github.io  
DOI: [10.5281/ZENODO.23310741](https://doi.org/10.5281/zenodo.23310741)

## Contact & Licensing

**Commercial Licensing & Consultancy:** [evelyn.caro.cloud@gmail.com](mailto:evelyn.caro.cloud@gmail.com)  
**Services:** Sovereign AI readiness, compliance audits, emergency rescues — see [qaevelyn.github.io/services](https://qaevelyn.github.io/services/)

© 2027 Evelyn Caro. All rights reserved.

## Provenance — EvidenceFlow

EvidenceFlow was specified and directed by Evelyn Caro and implemented by an AI coding assistant working directly from her discussions, requirements, and review. Ms. Caro has never viewed, used, or derived any part of EvidenceFlow from code authored by Asaif Ali, and this repository recognizes no attribution to him for EvidenceFlow. Any earlier note suggesting a shared origin is superseded by this statement (ruling of 2026-10-26).

## Automation map

| File | What it does | When it runs |
|---|---|---|
| tools/build-book.py | Builds Book 2 chapter pages, page numbers and cover | Run by hand, and by book2-pagination.yml |
| .github/workflows/book2-pagination.yml | Rebuilds Book 2 | Push touching books/consultancy/pages |
| books/consultancy/site.json, receipts.json | Book 2 call to action, receipt links | Read by build-book.py |
| white-papers/update_manifest.py | Syncs manifest.json from paper front matter | Run by sync-manifest.yml |
| .github/workflows/sync-manifest.yml | Runs update_manifest.py and update_rss.py | Push touching white-papers/*.md |
| manifest-insert.py | Reconciles the manifest, the tracker, and The Record list on white-papers/index.html | Run by hand after each new paper |
| tools/tm_guard.py | Blocks commits with bare trademark marks | Commit hook |
| tools/records/build_ships_manifest.py, build_tracker.py | Ships manifest and white paper tracker | Records sync |
| .github/workflows/records-sync.yml | Rebuilds manifests, tracker, and the drift and layer reports from the lookbook | Scheduled, commits as records-sync[bot] |
| tools/records/drift_check.py, layer_check.py | Write site/DRIFT_REPORT.md and site/LAYER_REPORT.md | Run by records-sync.yml |
| site/build_mir_index.py | Rebuilds site/mir-index.json from public content files | Run by hand after editing any public page: python3 site/build_mir_index.py |
