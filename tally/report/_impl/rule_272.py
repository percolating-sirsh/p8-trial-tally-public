"""Rule 272 of report."""


def rule_272(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 272000)
