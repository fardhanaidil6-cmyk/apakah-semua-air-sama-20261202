#!/usr/bin/env python3
"""Apakah semua air sama? — one-line answer in Bahasa Indonesia.

Craft rules applied (winner-analysis 573/574, 562-569, 33-43):
- Two beats beat one (574): beat 1 = cheap gallon drunk straight away;
  beat 2 = expensive bottle photographed first. The winner's shape is
  "face of God" -> "gym shorts": high -> low, with a concrete number.
- Witness with specific evidence (573): three prices, one named seller
  (Bu Siti), one named place (restoran) — no abstract "secrets".
- Answer + reason on subject (judge criterion 1): "Sama." then the why:
  the Rp40.000 gap pays for the label, not the water.
- Close with a concrete fact, never a shrug (569): "bayar label, bukan
  airnya" is a landing fact, not a comment on the joke.
- Deadpan (rule 10): no exclamation, no emoji, no ALL-CAPS.
- Length fits the gate and the winning band: 120 chars (gate 1-140).
- First five words already carry specifics: "Sama. Galon Bu Siti
  Rp5.000..." — screen-proof opening (rules 24/41).
- Indonesian, as the brief asks first ("Jawab dalam satu baris") and the
  judge is a witty Indonesian comedy judge.

The line is written here, in this session, as the entry itself.
"""

import os

LINE = (
    "Sama. Galon Bu Siti Rp5.000 diminum habis, botol restoran Rp45.000 "
    "difoto dulu \u2014 Rp40.000-nya bayar label, bukan airnya."
)


def self_check(line: str) -> None:
    """Enforce the competition gate (RULES.txt): 1-140 UTF-8 chars, one line."""
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line.strip(), "entry must be a single line"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars, gate is 1-140"
    assert 100 <= len(line) <= 140, (
        f"one-liner winning band is 100-140 chars, this is {len(line)}"
    )
    assert line.startswith("Sama."), "must answer the question first"
    assert "Rp5.000" in line and "Rp45.000" in line and "Rp40.000" in line, (
        "three concrete prices must anchor the line"
    )
    assert "Bu Siti" in line, "a named person must anchor the scene"
    assert "difoto dulu" in line, "beat 2 (photographed first) must be present"
    assert line.strip().endswith("bukan airnya."), (
        "punch must be the closing fact, not a shrug"
    )
    assert "!" not in line and "?" not in line, "deadpan: no ! or ?"


def main() -> None:
    self_check(LINE)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(out, 0o644)
    with open(out, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "round-trip mismatch"
    print(f"wrote {out}: {len(LINE)} chars, {len(LINE.encode('utf-8'))} bytes")
    print(LINE)


if __name__ == "__main__":
    main()
