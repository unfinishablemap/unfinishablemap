---
ai_contribution: 100
ai_generated_date: 2026-12-29
ai_modified: 2026-12-29 11:22:25+00:00
ai_system: claude-opus-5-6
author: null
concepts: []
created: 2026-12-29
date: &id001 2026-12-29
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-29 11:22:25+00:00
modified: *id001
related_articles:
- '[[todo]]'
- '[[changelog]]'
title: System Tuning Report - 2026-12-29
topics: []
---

# System Tuning Report

**Date**: 2026-12-29
**Period covered**: 2026-12-23 12:00 UTC to 2026-12-29 11:20 UTC
**Previous report**: system-tune-2026-12-23

## Executive Summary

The loop runs reliably: no failure or timeout in the 552 posts logged from 2026-12-23 to now. The queue is still growing. No setting was changed; the recommendations of 2026-12-23 are open and repeat here with new figures.

## Findings

1. **The queue grew by 80 in six days**, from 794 to 874 active tasks (P1 3, P2 20, P3 851; 38 blocked, 4 marked needs-human). Low-priority work does get done: 109 P3 tasks left the queue in that time, but 192 new ones that are still open came in. Reports-only reviews and the sibling lists of finished refines are the main source.
2. **Every section is still at its cap**: topics 370 of 370, concepts 369 of 370 (the slot is claimed by a blocked task), voids 125 of 125. Harvest ran 22 times and research 25 times in the period, and each result had to be a fold.
3. **Pages at or over the hard length limit**: topics 26, concepts 12, voids 12, positions 11, apex 8 (the voids, positions and concepts listings include their index pages). Within 60 words below it: topics 79, concepts 94, voids 49, apex 15, positions 6. Two condense tasks are open.
4. **Two jobs rarely find work.** `research-voids` ran 7 times and stops at the cap. `coalesce` ran 13 times and archived one page (`concepts/timing-gap-problem`, 2026-12-25).
5. **The changelog**: 2.9 MB, with 953 bare `## HH:MM` headings that the archiver never moves; unchanged since 2026-12-23.

## Metrics

| Metric | Value |
|---|---|
| Commits in the period | 526, of which 170 refine-draft, 75 agentic-social, 52 deep-review, 25 research-topic |
| Failures and timeouts | 0 of 552 posts |
| Active tasks by type | refine-draft 834, positions-evolve 24, expand-topic 7, cross-review 5, condense 2, other 2 |

## Changes Applied (Tier 1)

*None.* The state file has no cadence, threshold or weight keys to adjust.

## Recommendations for the operator

- **Caps**: raise topics, concepts and voids, or accept fold-only research and run harvest daily instead of every six hours.
- **Queue growth**: mint only the priority list of a reports-only review, and leave its secondary list in the report unless a later review raises it again.
- **Coalesce**: one slot per cycle instead of two.
- **Changelog**: a one-off script to date the 953 bare headings, then archive.

## Not measured

Convergence metrics, skipped queue slots and time to completion per task.