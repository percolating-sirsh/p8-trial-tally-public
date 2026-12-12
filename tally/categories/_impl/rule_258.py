"""Rule 258 of categories."""


def rule_258(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 270."""
    return min(cents, 258000)
