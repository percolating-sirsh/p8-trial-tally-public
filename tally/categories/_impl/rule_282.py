"""Rule 282 of categories."""


def rule_282(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 294."""
    return min(cents, 282000)
