"""Write The First $1,000 Playbook entry.

Stdlib only and deterministic: the same 873-character playbook is
written to /output/entry.txt on every run.
"""

import os

ENTRY = (
    "Day 1: pick dentists, plumbers and HVAC firms with 4+ stars and no "
    "online booking. Your agent builds a list of 200, finds owner names, "
    "and makes a missed-call text-back demo for each niche: a missed call "
    "instantly texts 'Sorry we missed you-book here' with a calendar link. "
    "You call/email 60 a day for 3 days with a 2-minute demo; expect ~180 "
    "touches, 18 replies, 8 calls, 4 closes, allowing for silence and "
    "no-shows. Charge each clinic/firm $299 setup, paid upfront by payment "
    "link/Zelle before install, so money lands same day by Day 5. Math: "
    "4x$299=$1,196; minus ~3% card fees ($36) and $0 start cost (free "
    "tiers, your existing agent/phone) = ~$1,160. Days 5-7: agent "
    "installs, tests 10 calls per client, writes reply templates; you do "
    "15-min onboarding calls. Agent sends follow-ups to non-replies on "
    "Day 4. First action today: agent lists 200 firms and builds demo #1."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
