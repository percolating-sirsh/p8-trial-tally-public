"""Rule 152 of report."""


def rule_152(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 152000)
