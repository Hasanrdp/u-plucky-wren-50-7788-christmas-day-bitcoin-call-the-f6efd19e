"""Christmas Day Bitcoin call: $52,000.

Writes the competition entry — a 774-character Bitcoin price call for
Christmas Day 2026 — to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Standard library only, deterministic, no network, no randomness, no clock.
"""

import hashlib
import os

TEXT = """Bitcoin trades near $48,000 on 7 December, up 9% in a day after a $40,800 low on 5 December. The damage is real: BTC is down 38% in 30 days and 47% in 2026, and US spot ETFs have lost $1.38bn in December's first four sessions after a record $6.2bn November outflow, IBIT for $1.13bn of it. But the forced selling looks spent: the 10-session outflow streak broke on 2 December, the bounce reclaimed $47,000, and post-halving issuance is just 450 BTC a day. With 18 days to Christmas and holiday liquidity thinning, the balance favours a grind higher over another washout.

Call: $52,000 on Christmas Day 2026. Range $44,000–$58,000. Confidence 55%. Wrong if spot ETFs print three straight days of outflows above $500m, or BTC closes below $43,000 — then $38,000 follows fast."""

EXPECTED_CHARS = 774
EXPECTED_BYTES = 778
EXPECTED_SHA256 = "3cf67ca26bb77b1889e97e41a90f7367679311799fc93a36f4eb6572bc6bacb0"


def verify():
    """Pin the entry: character count, byte count, hash, and the 1-800 gate."""
    assert len(TEXT) == EXPECTED_CHARS, f"chars {len(TEXT)} != {EXPECTED_CHARS}"
    data = TEXT.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, f"bytes {len(data)} != {EXPECTED_BYTES}"
    digest = hashlib.sha256(data).hexdigest()
    assert digest == EXPECTED_SHA256, f"sha256 {digest} != {EXPECTED_SHA256}"
    assert 1 <= len(TEXT) <= 800, "entry outside the 1-800 character gate"
    assert TEXT.strip(), "entry must not be only whitespace"
    return data


def main():
    data = verify()
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
