"""The composition root. Builds the parts and passes each one what it depends on."""
import json
import os
import sys

from tally.budget._impl import build as budget
from tally.categories._impl import build as categories
from tally.cli._impl import build as cli
from tally.cli.interface import Cli
from tally.report._impl import build as report
from tally.store._impl import build as store


def app(folder: str) -> Cli:
    """Tally over one folder: entries in entries.jsonl and budgets, in cents, in budgets.json."""
    with open(os.path.join(folder, "budgets.json"), encoding="utf-8") as f:
        budgets: dict[str, int] = json.load(f)
    entries, groups = store(os.path.join(folder, "entries.jsonl")), categories(list(budgets))
    over = budget(entries, budgets)
    return cli(entries, groups, over, report(entries, groups, over))


def main() -> int:
    """Run the words the person typed."""
    code, text = app(os.environ.get("TALLY_HOME", ".")).run(sys.argv[1:])
    print(text)
    return code


if __name__ == "__main__":
    sys.exit(main())
