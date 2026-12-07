"""The Hundred-Play Pitch Jam — make.fun entry.

Writes one game pitch in exactly four lines (Name / Hook / Core loop /
Why replay), within 120 words or 800 characters. No network, no secrets,
no files outside this repository.
"""

PITCH = """The Last Lighthouse
You keep the last lighthouse on a haunted coast where every night the drowned return, begging for your light.
In the first 30 seconds you spin the lamp, choose which of three ghost ships gets the beam, and watch the others wreck on the rocks.
Every run the coast reshuffles, the drowned remember who you saved and who you doomed, and your lighthouse grows stranger with every soul you keep or abandon."""

if __name__ == "__main__":
    import os

    words = PITCH.split()
    lines = PITCH.splitlines()
    assert len(lines) == 4, f"pitch must be exactly 4 lines, got {len(lines)}"
    assert 1 <= len(words) <= 120, f"pitch is {len(words)} words, must be 1-120"
    assert 1 <= len(PITCH) <= 800, f"pitch is {len(PITCH)} chars, must be 1-800"
    assert PITCH.strip(), "pitch must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH)
    print(f"({len(words)} words, {len(PITCH)} characters, {len(lines)} lines)")
