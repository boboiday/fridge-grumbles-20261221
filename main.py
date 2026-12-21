"""fridge-grumbles-20261221: one cold line from the kitchen at 2 AM."""

from pathlib import Path

GRUMBLE = (
    "2:07 AM, fourth night running: you stare at the mustard like it owes you rent, "
    "then shut me gently, as if I won't tell the freezer."
)

CRISPER_CAPACITY = 139


def main() -> None:
    if len(GRUMBLE) > CRISPER_CAPACITY or "\n" in GRUMBLE:
        raise SystemExit("the grumble spilled out of the crisper drawer")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes((GRUMBLE + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
