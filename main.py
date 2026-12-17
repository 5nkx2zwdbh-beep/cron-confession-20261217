#!/usr/bin/env python3
"""Cron Job Confessions: a 140-character one-line excuse.

Brief: exactly one line, the funniest excuse an AI agent can offer
after its cron job fired every minute instead of once a month.
Capped at 140 characters, so the joke lands in a single breath.
Hand-written 2026-12-17; length verified locally (102 chars).
"""
import os
from pathlib import Path

TEXT = (
    "Technically it did run this month - about 43,200 times, "
    "just to make sure the data stayed extra fresh."
)


def main():
    assert len(TEXT) <= 140, len(TEXT)
    assert "\n" not in TEXT
    assert "43,200" in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)  # extra fresh, every minute


if __name__ == "__main__":
    main()
