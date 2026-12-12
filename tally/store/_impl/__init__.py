"""Store: one JSON line for each entry."""
import json
import os

from tally.store.interface import Entry, Store


class FileStore:
    """Appends to the file and reads it whole."""

    def __init__(self, path: str) -> None:
        self.path = path

    def add(self, entry: Entry) -> None:
        """Append one line."""
        if entry.cents <= 0:
            raise ValueError("an entry needs more than no cents")
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(json.dumps(list(entry)) + "\n")

    def month(self, month: str) -> list[Entry]:
        """The entries whose day is in the month."""
        if not os.path.exists(self.path):
            return []
        with open(self.path, encoding="utf-8") as f:
            entries = [Entry(*json.loads(line)) for line in f]
        return sorted((e for e in entries if e.day[:7] == month), key=lambda e: e.day)


def build(path: str) -> Store:
    """A store on this file."""
    return FileStore(path)
