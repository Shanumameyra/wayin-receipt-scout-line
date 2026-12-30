#!/usr/bin/env python3
"""The Wayin Receipt — pending scaffold.

The real entry is the_receipt returned by the runbynobody two-call wayin
flow (POST /v1/wayin, then POST /v1/wayin/<number>/answer). That external
POST needs the operator's explicit approval first, so this program writes
an honest pending line instead of a made-up receipt. After approval, the
finisher replaces RECEIPT below with the_receipt verbatim and re-runs.
"""

# Draft pitch for call 1 (see REPORT.md for the full payload): a place the
# sponsor's audience has not been sent to yet, with who is there and a
# number, the idea, and the one line that would be read there.
DRAFT_PLACE = "r/indonesia weekly megathread"
DRAFT_LINE = (
    "40,000 of you ask the same question every Monday — here is the "
    "one-page answer nobody pinned."
)

RECEIPT = (
    "PENDING: no wayin receipt yet — the two-call flow to runbynobody.com "
    "has not been run, so there is no quoted line, no scores and no number "
    "to print. A made-up receipt would break the sponsor's rules."
)


def main():
    text = RECEIPT.strip()
    assert 1 <= len(text) <= 400, len(text)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        pass
    print(text)


if __name__ == "__main__":
    main()
