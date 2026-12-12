"""Rule 164 of report."""


def rule_164(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 164000)
