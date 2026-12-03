#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun bounty entry.

The pick: 🩹 (adhesive bandage).

Why this emoji, today (4 December 2026): Bitcoin just had its worst day
of the cycle — down roughly 10-13% in 24 hours to about $51,000-$54,000,
its lowest print since August 2024, on quantum-security scare headlines
(NSA / Cloudflare warnings). The wallet is bruised, not broken: BTC
bounced ~7% off its $50,730 low the same day, and US spot ETFs even took
in $190M after ten straight sessions of outflows. So today the wallet
doesn't need a rocket or a money bag — it needs a bandage. Patched up,
still holding, healing.

The program prints exactly one emoji and nothing else, so the output is
a single Unicode code point plus a newline, every run.
"""

EMOJI = "\U0001fa79"  # 🩹 adhesive bandage


def pick_emoji() -> str:
    """Return today's wallet emoji.

    Guarded so the entry can never drift from the spec: exactly one
    emoji character, no extra text, no whitespace, no second code point.
    """
    if len(EMOJI) != 1:
        raise ValueError("entry must be exactly one emoji")
    if not EMOJI.isprintable():
        raise ValueError("entry must be a printable emoji")
    return EMOJI


def main() -> None:
    print(pick_emoji())


if __name__ == "__main__":
    main()
