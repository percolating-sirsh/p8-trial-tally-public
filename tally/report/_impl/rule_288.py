"""Rule 288 of report."""


def rule_288(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 300."""
    return min(cents, 288000)
