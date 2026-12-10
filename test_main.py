# SPDX-License-Identifier: MIT
"""Gate test: run main.py, assert /output/entry.txt is the survivor line."""
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parent
EXPECTED = "By December 2027, 55% chance most agent API calls paid through x402 settle in USDT on Lightning, the dollar rail Tether switched on for Bitcoin on March 21, 2026."


def test_entry_gate() -> None:
    subprocess.run([sys.executable, str(REPO / "main.py")], check=True)
    text = pathlib.Path("/output/entry.txt").read_text(encoding="utf-8")
    line = text.strip()
    assert line == EXPECTED, "survivor text changed"
    assert 1 <= len(line) <= 200
    assert "\n" not in line
    assert text.count("\n") == 1 and text.endswith("\n")
    assert "2027" in line and "x402" in line and "agent" in line
    assert "USDT on Lightning" in line and "March 21, 2026" in line
    assert "55%" in line
    assert "not USDC" not in line and "Coinbase" not in line
    print(f"PASS gate: {len(line)} chars, one line")
    print(line)


if __name__ == "__main__":
    test_entry_gate()
