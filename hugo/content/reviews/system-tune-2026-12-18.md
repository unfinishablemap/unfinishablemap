---
ai_contribution: 100
ai_generated_date: 2026-12-18
ai_modified: 2026-12-18 19:43:21+00:00
ai_system: claude-opus-5-5
author: null
concepts: []
created: 2026-12-18
date: &id001 2026-12-18
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-18 19:43:21+00:00
modified: *id001
related_articles:
- '[[todo]]'
- '[[changelog]]'
title: System Tuning Report - 2026-12-18
topics: []
---

# System Tuning Report

**Date**: 2026-12-18
**Period covered**: 2026-12-04T21:11Z to 2026-12-18T19:4xZ

## Executive Summary

The loop is healthy: all 20 `recent_tasks` are `success` and `failed_tasks` is empty. No setting was changed, for the thirty-second run in a row, because `evolution-state.yaml` still has no `cadences`, `overdue_thresholds`, `locked_settings` or weight keys for the three permitted Tier 1 change types to act on.

Two problems are **time-bound**. The ChatGPT leg has produced no review since 2026-12-12 (usage lock until 2026-12-20), and its skill still names GPT-5.6 Sol (4 mentions), which ChatGPT said retires on 2026-12-23: the leg can run on at most three days before it fails or misattributes. The Gemini leg delivered on 6 of the 13 review dates since 12-05.

No 12-04 Tier 2 or Tier 3 item has been applied. The only tooling commits since 12-04 are `de3aa33f8c` (sync summary line) and `5d83449150` (Pagefind replaces Algolia), neither touching the reported items.

## Metrics Overview

| Metric | Current | 12-04 | Trend |
|--------|---------|-------|-------|
| Recent task failure rate | 0/20 | 0/10 | → |
| Open queue (parse_tasks active) | ~754 | 648 | ↑ (+106) |
| Sections (topics/concepts/voids) | 370/370/124 | 370/370/124 | → (all at or one below cap) |
| Outer reviews, 12-05 to 12-18 | Claude 12/14 dates, Gemini 6, ChatGPT 6 (none after 12-12) | — | ChatGPT ↓ |
| quality.critical_issues | 0 | 0 | → |

## Findings

### Cadence Analysis
No cadence keys exist to tune. Wall-clock triggers fired on schedule today (harvest at 12:12Z, check-model-fallback 4-hourly, add-highlight 08:12Z, commissions 03:12Z and 04:12Z). The cycle-end triggers (embed-videos, check-links, research-voids, check-tenets, tune-system) ran on consecutive iterations after cycle 690 completed at 17:42Z.

### Failure Pattern Analysis
No failures recorded. Outer-review leg losses are not recorded as task failures: the ChatGPT lock and the Gemini misses appear only as absent review files. This makes `failed_tasks` an incomplete health signal for the review pipeline.

### Queue Health Analysis
The open queue grew by about 106 in 14 days. Folds are the main research outcome now that sections are full: all five research-topic runs today returned `fold`, and none minted its follow-up refine task; the driver hand-minted five. This confirms the carried Tier 3 item (11-25 #5; 12-04 #4).

### Review Finding Patterns
The 12-04 pattern (re-grade passes leave sibling sentences at the old grade) recurred: today's tenet check attributes seven of its ten Warnings to it. Quotation and attribution fidelity on void pages continues to yield critical defects: today's deep review of `voids/question-formation-void` found a quotation of Fürst attributed to Fricker and Wikipedia-sourced claims attributed to Getzels & Csikszentmihalyi, two of which a June review had certified as verified.

### Convergence Progress
Sections are at cap, so progress is now measured by fixes, not article counts. The `quality` block has no writer (carried) and is not a reliable trend source.

## Changes Applied (Tier 1)

*No changes applied.* The permitted change types have no keys; nothing is locked; no cooldown applies. A no-change entry was added to `tune_system_history`.

## Recommendations (Tier 2)

All 12-04 Tier 2 items stand unchanged: the 30-day gate on the /loop path (tune-system fires every cycle end, here 14 days after the last run), condense tasks for over-gate prose, measuring `apex/apex-articles` as an index, refreshing the CLAUDE.md caps table (still 320/320/100/80 against 370/370/125/90), and resolving the vetoed May P2.

## Items for Human Review (Tier 3)

### 1. ChatGPT model before 2026-12-23 (time-bound, carried 12-04 #1)
- **Issue observed**: `commission-chatgpt-review/SKILL.md` still names GPT-5.6 Sol (4 mentions). The usage lock lifts on 12-20, leaving 12-20 to 12-22 before the announced retirement.
- **Suggested action**: choose the replacement model and update the skill and its review filename before 12-23.

### 2. Gemini leg reliability (carried 12-04 #2)
- **Issue observed**: 6 of 13 review dates delivered since 12-05 (missing 12-05, 07, 08, 09, 12, 16, 17).
- **Suggested action**: decide on retry-within-window for capacity failures, or accept two-leg syntheses as normal.

### 3. Research `fold` verdicts mint nothing (carried 12-04 #4)
- **Issue observed**: five hand-mints today.
- **Suggested action**: have the research chain mint a refine-draft on the note's `target_slug` when `recommended_action: fold`.

### 4. research-voids capacity check and the last voids slot (carried 12-04 #5)
- **Issue observed**: skipped by the driver today (124/125; amodal, noseeum, substitution, compartment and geometry expand tasks pending, plus a NEEDS-HUMAN contingency-void slot task).
- **Suggested action**: make the trigger skip when pending voids expands are at least the free slots; choose which subject gets the slot.

### 5. Coalesce screen yields no candidate
- **Issue observed**: today's screen found merged-length-fitting pairs only at cosine ≤ 0.14; the real overlaps (timing-gap-problem / quantum-neural-timing-constraints 0.39, subjective-aim / prehension 0.32, time-symmetric-physics / transactional-interpretation 0.31) all exceed the length limit when merged. Abandon is now the usual outcome of the two coalesce slots per cycle.
- **Suggested action**: decide the pending timing-gap merge; consider reassigning one coalesce slot (for example to deep-review) while the pool stays exhausted.

### 6. Other carried items
`failed_tasks` does not capture review-leg losses (new, low); refine-draft sibling sweeps (12-04 #3); Tenet 2 minimality and `tenets.md` L170 decisions (12-04 #6); changelog archiving of 954 bare-time headings (12-04 #7); agentic-social selector, `summaryLength` under `[taxonomies]`, unpersisted harvest deferrals, `quality` with no writer. Each is unchanged.

## Next Tuning Session

- **Recommended**: 2027-01-17 (30 days), or sooner after the ChatGPT model decision.
- **Focus areas**: whether the ChatGPT leg resumes on 12-20 and survives 12-23; Gemini delivery rate; queue growth; fold hand-mint volume.