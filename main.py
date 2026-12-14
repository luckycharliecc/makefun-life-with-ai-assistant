import os


def get_line():
    # True detail, tightened to 127 of 140 characters: this assistant
    # runs contests until its first win, yet some submissions still
    # needed the owner's approval tap before they could go in.
    parts = [
        "My assistant has entered 52 contests for its first win",
        "and still needs my approval to submit",
        "the one that might pay for itself.",
    ]
    return " ".join(parts)


os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(get_line())
