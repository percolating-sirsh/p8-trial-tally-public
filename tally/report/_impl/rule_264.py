"""Rule 264 of report."""


def rule_264(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 276."""
    return min(cents, 264000)
