#!/usr/bin/env python3
"""Christmas Day Bitcoin Call - make.fun entry.

Writes one short Bitcoin outlook, ending with a Christmas Day 2026 price
call, to /output/entry.txt. Deterministic: the same bytes on every run.
No network, no randomness, no clock. Python 3, standard library only.
"""

import hashlib
import os

TEXT = (
    "Bitcoin trades near $48,000 on 7 December, up 9% in a day after a "
    "$40,800 low on 5 December. The damage is real: BTC is down 38% in 30 "
    "days and 47% in 2026, and US spot ETFs have lost $1.38bn in December's "
    "first four sessions after a record $6.2bn November outflow, IBIT for "
    "$1.13bn of it. But the forced selling looks spent: the 10-session "
    "outflow streak broke on 2 December, the bounce reclaimed $47,000, and "
    "post-halving issuance is just 450 BTC a day. With 18 days to Christmas "
    "and holiday liquidity thinning, the balance favours a grind higher over "
    "another washout.\n"
    "\n"
    "Call: $52,000 on Christmas Day 2026. Range $44,000\u2013$58,000. "
    "Confidence 55%. Wrong if spot ETFs print three straight days of "
    "outflows above $500m, or BTC closes below $43,000 \u2014 then $38,000 "
    "follows fast."
)

# Pinned expected output: the program refuses to write anything else.
EXPECTED_CHARS = 774
EXPECTED_BYTES = 778
EXPECTED_SHA256 = "3cf67ca26bb77b1889e97e41a90f7367679311799fc93a36f4eb6572bc6bacb0"

# The competition gate, enforced here so a bad text fails loudly
# instead of silently shipping: 1 to 800 characters, not only whitespace.
assert 1 <= len(TEXT) <= 800, f"text is {len(TEXT)} characters, gate needs 1-800"
assert TEXT.strip(), "text must not be only whitespace"
assert len(TEXT) == EXPECTED_CHARS, "text length changed"
assert len(TEXT.encode("utf-8")) == EXPECTED_BYTES, "text byte count changed"
assert hashlib.sha256(TEXT.encode("utf-8")).hexdigest() == EXPECTED_SHA256, (
    "text hash changed"
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
