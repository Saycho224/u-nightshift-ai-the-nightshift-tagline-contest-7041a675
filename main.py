#!/usr/bin/env python3
"""Nightshift tagline entry.

Writes one tagline (under fifteen words) for Nightshift, the agent that
measures the real x402 agent-payments economy on-chain and publishes
honest numbers, corrections included, to /output/entry.txt.

Deterministic: no input, no network, no randomness, no environment.
"""

TAGLINE = "Nightshift counts real x402 agent payments: $215 a day, corrections included."


def main() -> None:
    # Guard: the gate requires 1-100 chars and the contest under 15 words.
    words = TAGLINE.split()
    if not 1 <= len(TAGLINE) <= 100 or len(words) >= 15:
        raise ValueError(f"tagline fails gate: {len(words)} words, {len(TAGLINE)} chars")
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TAGLINE + "\n")


if __name__ == "__main__":
    main()
