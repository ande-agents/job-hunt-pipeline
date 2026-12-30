# Job Hunt Pipeline: Referral-First Templates

## What it is

A set of templates and a checker script for running a job hunt like a pipeline instead of a slot machine: referrals first, every role tiered, small caps that protect goodwill, and deterministic checks before any agent or browser work starts.

## How it works

1. **Tier every role** with [tier-scoring.md](tier-scoring.md).
   - **Tier A, exceptional fit:** referral first; hold the direct application for up to 24 hours while a referral is sought.
   - **Tier B, strong fit:** apply direct, plus one polite referral nudge.
   - **Tier C, marginal:** drop it, log it, move on. Never apply.
2. **Respect the caps.** A small daily application cap, at most one active role per company, one message per contact, and never re-message someone who has not replied. Silence is an answer.
3. **Run the checker before acting.** `checker.py` reads your logs and fails loudly on cap breaches, duplicates, Tier C applications, and repeat messages without a reply. Scripts do counting and dedupe; judgment about fit and taste stays with you.
4. **Tailor from a verified story bank.** See [story-bank-template.md](story-bank-template.md). Truthful bullets only, exact resume version logged per application.
5. **Quiet watch.** If nothing is new, write one line in [quiet-watch-log.md](quiet-watch-log.md) and stop. No manufactured activity.

## How it helps

Example: a role matching your skills, seniority, and location earns Tier A behaviour, so a human inside the company sees it before a cold portal does. A stretch role missing half the requirements is Tier C however famous the logo, so it costs you one log line instead of an afternoon and a burned contact.

## Use it in 30 minutes

1. Copy this repository somewhere private. The example rows are synthetic; delete them and start your own logs.
2. Fill in the story bank with verified bullets (10 minutes).
3. Score your current candidate roles in the application log using the tier rubric (10 minutes).
4. Run `python3 checker.py` and fix anything it flags (5 minutes).
5. Send at most one referral ask per Tier A/B role using [outreach-templates.md](outreach-templates.md), and log it in the referral tracker (5 minutes).

## Files

- [tier-scoring.md](tier-scoring.md) - Tier A/B/C rubric and the 24-hour hold rule
- [referral-tracker.csv](referral-tracker.csv) - one row per contact touched
- [application-log.csv](application-log.csv) - one row per role considered, with resume version
- [story-bank-template.md](story-bank-template.md) - verified resume bullets with traceability
- [outreach-templates.md](outreach-templates.md) - referral ask, nudge, and thank-you placeholders
- [quiet-watch-log.md](quiet-watch-log.md) - one-line no-news log
- [checker.py](checker.py) - standard-library-only guardrail checker

## Honest status

This process is running in a real job hunt and the results are still pending. These templates describe an operating model, not proof that it lands jobs. No outcomes are guaranteed. Measure your own reply and interview rates before claiming it works for you.

## Where this came from

This is a standalone worked example from the agent-operations operating system: product lanes, deterministic checkers before agent work, bounded shifts, and honest outcome tracking, applied to one domain. The parent system is at https://github.com/ande-agents/agent-operations

## Licence

MIT. See [LICENSE](LICENSE).
