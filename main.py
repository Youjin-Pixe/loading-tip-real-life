import os

LINE = (
    "Tip: adulthood loads in the background; keep snacks nearby, save "
    "often, and distrust any progress bar whispering 'almost there'."
)


def emit() -> None:
    assert len(LINE.split()) <= 25
    assert 1 <= len(LINE) <= 160
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    emit()
