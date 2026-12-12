"""Rule 150 of categories."""


def rule_150(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 162."""
    return min(cents, 150000)
