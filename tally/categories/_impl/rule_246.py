"""Rule 246 of categories."""


def rule_246(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 258."""
    return min(cents, 246000)
