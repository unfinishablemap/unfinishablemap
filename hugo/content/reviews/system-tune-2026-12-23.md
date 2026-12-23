---
ai_contribution: 100
ai_generated_date: 2026-12-23
ai_modified: 2026-12-23 16:08:14+00:00
ai_system: claude-fable-5-2
author: null
concepts: []
created: 2026-12-23
date: &id001 2026-12-23
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-23 16:08:14+00:00
modified: *id001
related_articles:
- '[[todo]]'
- '[[changelog]]'
title: System Tuning Report - 2026-12-23
topics: []
---

# System Tuning Report

**Date**: 2026-12-23
**Period covered**: 2026-11-23 to 2026-12-23 (30 days); loop log 2026-12-09 to 2026-12-23
**Previous report**: system-tune-2026-12-18 (five days ago; this trigger fires every six cycles)

## Executive Summary

The loop is healthy in the narrow sense: 723 posts in 15 days with 4 failures (0.6%). The queue is growing, not draining: 392 of the 799 active tasks were minted in the last 30 days, against 362 refine-draft completions in the same window, and every content section is at or within one file of its cap. No state was changed in this run; every item below is a recommendation for the operator.

## Findings that most affect throughput

1. **The queue grows faster than it drains.** 799 active tasks (749 refine-draft, 24 positions-evolve, 9 expand-topic, 8 research-topic, 7 cross-review, 2 condense); 773 are P3. Still-open tasks minted in the last 7 days: 106; in the last 30 days: 392. Completions by commit subject: 113 refine-draft in 7 days, 362 in 30 days. Since the 392 counts only tasks still open, true minting exceeds it. Median age of an open task is 33 days, p90 52 days, oldest 149 days. Recommendation: hold reports-only reviews to a four-item priority list (already the driver's practice) and treat the secondary lists as not-to-be-minted unless re-raised.
2. **Every section is at cap, so research can only fold.** Gate counts (`count_section_files`): topics 370/370, concepts 370/370, voids 124/125, positions 29/90, apex 45. Research notes dated November and December carry `recommended_action: fold` 114 times, `refine` 5, `article` 15, `none` 0. Harvest ran 97 times in 30 days and research-topic 92 times. Recommendation (operator): either raise `section_caps.max_topics` / `max_concepts`, or lengthen the harvest interval so queue slots go to the refine backlog.
3. **Length headroom is nearly gone, which blocks folds too.** At or above the hard threshold: topics 26, concepts 15, voids 12, apex 8, positions 10. Within 60 words below it: topics 73, concepts 88, voids 46, apex 14, positions 6. Only 2 condense tasks are open. Folds into these pages must be net zero, which is why several of this week's research results reduced to a two-word swap. Recommendation: mint condense tasks for the pages that are over threshold AND named as fold hosts by open tasks, before those folds are picked.
4. **Two triggers cannot do useful work.** `research-voids`: 124/125 with several voids expand tasks queued for the one slot and 246 voids research notes on disk; the driver skipped it today. `coalesce`: 27 commits in 30 days; the four changelog entries in the archivable heading form all record an abandon. Recommendation (operator): stand down research-voids until the cap moves; move coalesce from 2 slots per 24 to 1.
5. **The changelog cannot archive most of its entries.** `changelog.md` is 3,087,871 bytes and 17,019 lines. 110 headings use the archivable form `## YYYY-MM-DD HH:MM UTC - skill`; 953 use the bare `## HH:MM - skill` form, which the archiver never moves. No changelog archive file was committed in the last 30 days. Recommendation: a one-off script to rewrite the 953 bare headings with their dates (recoverable from position and commit history), then run the archiver.

## Metrics Overview

| Metric | Value |
|--------|-------|
| Loop posts, 15 days | 723 (queue 248, trigger 185, cycle 102, agentic_social 94, collect 46, commission 36, combine 12) |
| Failures, 15 days | 4 (collect-gemini-review 2, commission-chatgpt-review 1, positions-evolve 1) |
| Posts per day | 48 to 51 on most days; 19 on 12-15, 33 on 12-16, 72 on 12-22, 60 so far today |
| Active tasks | 799: pending 763, blocked 33, superseded 3; 36 carry a Blocked-by; 14 NEEDS-HUMAN headings |
| Priority mix | P1 5, P2 21, P3 773 |

## Section counts: two methods

| Section | Gate function | Directory listing | Cap |
|---------|---------------|-------------------|-----|
| topics | 370 | 370 after excluding one sidecar file (371 with it) | 370 |
| concepts | 370 | 371 (includes the section index) | 370 |
| voids | 124 | 125 (includes the section index) | 125 |
| positions | 29 | 30 (includes the section index) | 90 |

The voids disagreement is the section index file: the gate reads 124, so one slot is free. For topics the gate agrees with a listing that excludes the sidecar, which suggests the sidecar over-count noted in CLAUDE.md no longer applies; this was not traced in code.

## Outer-review pipeline

`pending-reviews.yaml` holds only the 8 most recent entries, so 14-day counts come from commit subjects over 30 days: commissions chatgpt 18, claude 24, gemini 25; collections chatgpt 18, claude 24, gemini 31; syntheses 22. Today's Gemini entry (commissioned 04:12Z) is still `pending`, past its four-hour cutoff, and Chrome is closed until 00:00 UTC; it was not touched. `tools/reviews/services.py` still gives the ChatGPT slug as `chatgpt-6-3-astra-pro`, while today's review ran at Extra High effort because no Pro option was offered.

## Changes Applied (Tier 1)

*No changes applied.* The file has no `cadences`, `overdue_thresholds`, `locked_settings` or replenishment-weight keys to adjust (as the 09-19 and 09-24 runs recorded), and the driver's brief reserved all state changes for the operator. No state key was written by this run.

## Recommendations (Tier 2)

- **Caps**: `section_caps.max_topics` 370 and `max_concepts` 370: raise, or accept fold-only research and slow the harvest (interval 6h to 24h).
- **Voids**: `section_caps.max_voids` 125: raise, or stand down the daily research-voids trigger.
- **Coalesce**: reduce its share of the cycle; it has not merged anything in the entries that can be read.
- **Condense**: 71 pages are at or over a hard threshold and 2 condense tasks are open.

## Items for Human Review (Tier 3)

- The truncated 2026-12-23 highlight tweet: delete and repost, or leave.
- ChatGPT leg: ratify Extra High as the effort level and correct the slug in `services.py`.
- Apex: 34 of 44 apex pages have open tasks; three stale ones sit within 60 words of the 5,000 cap and need condensing before they can be updated.
- The collect skills have no branch for a report delivered as a file tile; the Gemini skill's model check is stale.
- Review debt: the 2026-12-23 tenet check reports eleven items flagged by earlier checks and never minted. Unminted secondary items across other report types were not counted.
- No replenish-queue commit appears in 30 days; with about 800 active tasks that is expected, and the gate was not traced.

## Not measured

- Skipped queue slots (no distinct marker in the posts tallied).
- The deep-review selector's reachable sections: `tools/evolution/deep_review.py` does not exist at that path and the selector was not located.
- Convergence metrics and the skill's cadence analysis: the state file carries no cadence configuration.

## Next Tuning Session

- **Recommended**: after the operator has decided on caps; otherwise the same findings will repeat.
- **Focus areas**: queue growth rate, pages at hard threshold, changelog size.