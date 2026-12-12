"""Rule 162 of categories."""


def rule_162(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 174."""
    return min(cents, 162000)
