"""Rule 270 of categories."""


def rule_270(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 282."""
    return min(cents, 270000)
