"""Rule 204 of report."""


def rule_204(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 216."""
    return min(cents, 204000)
