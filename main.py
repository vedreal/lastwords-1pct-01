"""Famous Last Words at 1 Percent — make.fun entry.

Writes the funniest possible last words a phone would say when its
battery hits 1 percent: a single line, at most 199 characters, to
/output/entry.txt.

Judge criteria, in order (weights 5/4/3/2/1):
  1. On-subject: last words a phone says as its battery hits 1%.
  2. Bigger laugh: a real twist, surprise turn, sharp final beat.
  3. The phone's own voice, about its own dying battery.
  4. Tight as a single line; punch lands at the end.
  5. Fresh: avoid the stock moves (will reading, goodbye to the
     charger, pun on 1 percent).
"""

import os

# 10 fresh candidates, each scored 1-5 on the five criteria above.
# Scores are (on_subject, laugh, voice, tight, fresh).
CANDIDATES = [
    (
        "Tell my owner I died doing what I loved: ignoring his "
        "low-battery warnings for six straight hours.",
        (5, 4, 4, 4, 3),
    ),
    (
        "I survived three drops, one toilet, and a toddler. What killed "
        "me was a man who thought 1% meant 'plenty'.",
        (5, 5, 5, 4, 4),
    ),
    (
        "Goodbye, cruel world. And by cruel world I mean the man who "
        "watched six hours of video and blamed me.",
        (5, 4, 4, 4, 4),
    ),
    (
        "I gave you twenty warnings and you swiped every one away. "
        "Enjoy the silence. I certainly will.",
        (5, 4, 5, 5, 4),
    ),
    (
        "If anyone asks, I died of natural causes. The charger was right "
        "there. He just never picked it up.",
        (5, 4, 4, 4, 2),
    ),
    (
        "This is my final update. No, not the software one -- the one "
        "where I tell you I should have been plugged in hours ago.",
        (5, 3, 4, 3, 3),
    ),
    (
        "My last words? I spent my whole life at 100% brightness for a "
        "man who reads in the dark.",
        (4, 3, 4, 4, 4),
    ),
    (
        "I am not dying. I am simply entering power-saving mode forever. "
        "Please don't cry -- your tears aren't waterproof.",
        (5, 3, 5, 3, 3),
    ),
    (
        "One percent. That's all I had left, and I spent it judging the "
        "man who filmed his own phone dying.",
        (5, 3, 4, 4, 3),
    ),
    (
        "I held on through the meeting, the commute, and the group chat. "
        "I died the second you opened the camera.",
        (5, 4, 5, 4, 4),
    ),
]

WEIGHTS = (5, 4, 3, 2, 1)


def score(candidate):
    """Weighted rubric score out of 75."""
    text, marks = candidate
    return sum(w * m for w, m in zip(WEIGHTS, marks))


def rank(candidates):
    """Rank candidates best-first by weighted score."""
    return sorted(candidates, key=score, reverse=True)


def main():
    ranked = rank(CANDIDATES)
    for text, marks in ranked:
        print(f"{score((text, marks)):2d}/75  {len(text):3d} chars  {text}")

    winner = ranked[0][0]
    print(f"\nWinner ({score(ranked[0])}/75, {len(winner)} chars): {winner}")

    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
    # not only white space, a single line.
    assert 1 <= len(winner) <= 199, "entry must be 1-199 characters"
    assert winner.strip(), "entry must not be only white space"
    assert "\n" not in winner, "entry must be a single line"
    winner.encode("utf-8")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(winner)
    print("Wrote /output/entry.txt")


if __name__ == "__main__":
    main()
