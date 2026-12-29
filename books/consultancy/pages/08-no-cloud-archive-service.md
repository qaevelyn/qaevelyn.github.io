---
layout: default
title: "No-Cloud AI Archive — The Service"
---

**What it is.** Your document corpus — contracts, manuals, case files, archives — ingested into a
verifiable, searchable archive that runs **without a cloud dependency**: no per-query cloud spend,
no third party holding your records, no silent loss.

**The promise, in one line.** Your mail never leaves your laptop, and if the build is interrupted it
resumes at row 201 instead of re-ingesting 50,000 messages. My own Ship 7 proof: a SQLite mail
archive bridged into a local Chroma store — 200 messages / 23,500 chunks in ~25 minutes on 8 GB of
RAM, watermark-based checkpointing, zero re-ingestion after a crash. [The migration receipt is public.](https://qaevelyn.github.io/white-papers/the-cache-is-not-the-corpus/)

**Why you can believe the "no loss" part.** My own corpus migration is public: a
[127/127 zero-loss migration with watermark checkpointing and idempotent writes](https://qaevelyn.github.io/white-papers/the-cache-is-not-the-corpus/),
with the livelock I found in my own monitoring watchdog diagnosed, corrected, and published in an
append-only corrections ledger.

**What you receive.** A documented archive build, an ingestion report (every file accounted for),
a runbook your staff can follow, and the corrections ledger standard applied from day one.

**The receipt rule.** Every claim on this page carries a link. Open them.
