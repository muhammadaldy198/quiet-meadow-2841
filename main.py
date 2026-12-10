# SPDX-License-Identifier: MIT
"""Write the one-line 2027 Bitcoin and AI-agent forecast to /output/entry.txt.

Survivor: rel-vs-asset split with a dated named catalyst (see evidence.md duel).
"""
import pathlib

LINE = "By December 2027, 55% chance most agent API calls paid through x402 settle in USDT on Lightning, the dollar rail Tether switched on for Bitcoin on March 21, 2026."
assert 1 <= len(LINE) <= 200 and "\n" not in LINE
out = pathlib.Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE + "\n", encoding="utf-8")
