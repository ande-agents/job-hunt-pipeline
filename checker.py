#!/usr/bin/env python3
"""Deterministic guardrails for a referral-first job hunt.

Reads application-log.csv and referral-tracker.csv and checks:
- daily application cap
- at most one applied role per company
- no duplicate applied role at the same company
- no re-messaging a contact who has not replied
- no Tier C role applied to

Standard library only. Prints PASS or FAIL with reasons.
Exit code 0 on PASS, 1 on FAIL.
"""

import argparse
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

APPLIED_STATUSES = {"applied", "submitted", "interviewing", "offer"}
TRUTHY = {"yes", "y", "true", "1"}


def read_rows(path):
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def norm(value):
    return (value or "").strip().lower()


def check(applications, referrals, daily_cap):
    problems = []
    applied = [r for r in applications if norm(r.get("status")) in APPLIED_STATUSES]

    per_day = Counter(norm(r.get("date")) for r in applied)
    for day, count in sorted(per_day.items()):
        if count > daily_cap:
            problems.append(
                f"daily cap exceeded on {day}: {count} applications (cap {daily_cap})"
            )

    roles_by_company = defaultdict(set)
    seen_roles = Counter()
    for row in applied:
        company = norm(row.get("company"))
        role = norm(row.get("role"))
        roles_by_company[company].add(role)
        seen_roles[(company, role)] += 1
        if norm(row.get("tier")) == "c":
            problems.append(
                f"Tier C role applied to: {row.get('company')} / {row.get('role')}"
            )
    for company, roles in sorted(roles_by_company.items()):
        if len(roles) > 1:
            problems.append(
                f"more than one applied role at {company}: {', '.join(sorted(roles))}"
            )
    for (company, role), count in sorted(seen_roles.items()):
        if count > 1:
            problems.append(f"duplicate application: {company} / {role} x{count}")

    for row in referrals:
        try:
            messages = int(row.get("message_count") or 0)
        except ValueError:
            problems.append(
                f"bad message_count for contact {row.get('contact_alias')}: "
                f"{row.get('message_count')!r}"
            )
            continue
        replied = norm(row.get("reply_received")) in TRUTHY
        if messages > 1 and not replied:
            problems.append(
                f"re-messaged without reply: {row.get('contact_alias')} at "
                f"{row.get('company')} ({messages} messages)"
            )

    return problems


def main(argv=None):
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(
        description="Check job-hunt logs against caps, dedupe, tier, "
        "and one-touch rules."
    )
    parser.add_argument(
        "--applications",
        default=str(here / "application-log.csv"),
        help="path to application-log.csv",
    )
    parser.add_argument(
        "--referrals",
        default=str(here / "referral-tracker.csv"),
        help="path to referral-tracker.csv",
    )
    parser.add_argument(
        "--daily-cap",
        type=int,
        default=8,
        help="maximum applications per day (default 8)",
    )
    args = parser.parse_args(argv)

    try:
        applications = read_rows(args.applications)
        referrals = read_rows(args.referrals)
    except OSError as error:
        print(f"FAIL: cannot read logs: {error}")
        return 1

    problems = check(applications, referrals, args.daily_cap)
    if problems:
        print("FAIL")
        for problem in problems:
            print(f"- {problem}")
        return 1
    print(
        f"PASS: {len(applications)} application rows, "
        f"{len(referrals)} referral rows, daily cap {args.daily_cap}, "
        "no cap, duplicate, Tier C, or one-touch violations."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
