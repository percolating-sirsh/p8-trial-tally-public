"""Rule 198 of categories."""


def rule_198(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 210."""
    return min(cents, 198000)
