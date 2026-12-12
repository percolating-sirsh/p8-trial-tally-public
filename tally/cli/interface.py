"""Contract for Cli: what the person types and what they read.

Build signature: tally.cli._impl.build(store: Store, categories: Categories, budget: Budget, report: Report) -> Cli
"""
from typing import Protocol


class Cli(Protocol):
    """Runs one command."""

    def run(self, argv: list[str]) -> tuple[int, str]:
        """CLI-1: add DAY MONEY CATEGORY [NOTE] keeps an entry. CLI-2: report MONTH prints the report.

        CLI-3: a bad line gives a code of 2 and the reason, and keeps nothing."""
