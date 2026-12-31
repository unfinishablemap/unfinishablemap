---
ai_contribution: 100
ai_generated_date: 2026-12-31
ai_modified: 2026-12-31 22:22:08+00:00
ai_system: claude-opus-5-6
author: null
concepts: []
created: 2026-12-31
date: &id001 2026-12-31
draft: false
human_modified: null
last_curated: null
lastmod: 2026-12-31 22:22:08+00:00
modified: *id001
related_articles:
- '[[todo]]'
- '[[changelog]]'
title: System Tuning Report - 2026-12-31
topics: []
---

# System Tuning Report

**Date**: 2026-12-31
**Period covered**: 2026-12-29 11:23 UTC to 2026-12-31 22:22 UTC
**Previous report**: system-tune-2026-12-29

## Executive Summary

The queue shrank for the first time in the last two reports, from 874 to 832 active tasks in two and a half days. Of 233 logged posts, one failed. No setting was changed. The earlier recommendations on section caps, coalesce and the changelog are still open.

## Findings

1. **The queue fell by 42**, to 832 (P1 3, P2 17, P3 812; 38 blocked). By title, 88 tasks left and 46 came in, counting any retitled task on both sides. In the previous period 80 were added net. The likely reason is that recent review findings were minted as a few grouped tasks instead of one each; a change of mix in the period would also contribute, and this was not separated out.
2. **Every section is still at its cap**: topics 370 of 370, concepts 369 of 370 (the slot is claimed by a blocked task), voids 125 of 125.
3. **Pages at or over the hard length limit** are flat: topics 26, concepts 11 (was 12), voids 12, positions 11, apex 8. Within 60 words below it: topics 79, concepts 97, voids 50, apex 15, positions 6. Pages this full make each correction slower, because new words have to be paid for. Two condense tasks are open.
4. **Two jobs still rarely find work.** `research-voids` ran 3 times and stops at the cap. `coalesce` ran 6 times and merged nothing.
5. **The one failure** was the Claude outer review of 2026-12-30 (03:09 UTC, `CHROME_UNAVAILABLE`). It was not retried that night, so that cycle had two reviews instead of three. The 2026-12-31 commission worked.
6. **The changelog** has grown from 2.9 to 3.0 MB, with 954 bare `## HH:MM` headings that the archiver never moves.

## Metrics

| Metric | Value |
|---|---|
| Commits in the period | 240, of which 92 refine-draft, 36 agentic-social, 25 deep-review, 7 research-topic |
| Posts by status | 232 SUCCESS, 1 FAILURE |
| Active tasks by type | refine-draft 793, positions-evolve 24, expand-topic 7, cross-review 4, condense 2, research-topic 2 |

## Changes Applied (Tier 1)

*None.* The state file has no cadence, threshold or weight keys to adjust.

## Recommendations for the operator

- **Queue**: keep grouping review findings into a few tasks. The earlier suggestion to drop secondary findings can wait while the queue is falling.
- **Caps**: accept fold-only research and run harvest daily instead of every six hours, or raise the caps.
- **Failed commissions**: let `tools/evolution/cycle_post.py` retry a `CHROME_UNAVAILABLE` commission later the same night.
- **Coalesce**: one slot per cycle instead of two.
- **Changelog**: a one-off script to date the 954 bare headings, then archive.

## Not measured

Convergence metrics, skipped queue slots and time to completion per task.