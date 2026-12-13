"""Being human, reviewed like a product with no returns counter."""

import os

STARS = "★★☆☆☆"
BODY = (
    "Great graphics, but the character needs eight hours of charging, "
    "leaks when sad, and the 18-year tutorial never explains taxes."
)
ENTRY = f"{STARS} {BODY}"


def publish() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    publish()
