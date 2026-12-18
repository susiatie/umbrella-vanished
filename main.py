# The umbrella explains itself. One line to /output/entry.txt.
# Greg, for the record, keeps it by the door.
from pathlib import Path

STATEMENT = (
    "I didn't vanish, Sarah. At 8:03 on Platform 2 you traded me for a "
    "coffee, a phone call, and a man named Greg holding a bigger umbrella. "
    "I live with Greg now. He opens me indoors, but at least he remembers "
    "my name: the black one with the bent rib."
)


class Entry:
    def __init__(self, text):
        self.text = text

    def save(self, folder="/output"):
        Path(folder).mkdir(parents=True, exist_ok=True)
        Path(folder, "entry.txt").write_text(self.text, encoding="utf-8")


if __name__ == "__main__":
    Entry(STATEMENT).save()
