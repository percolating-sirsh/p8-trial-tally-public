"""Rule 174 of categories."""


def rule_174(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 186."""
    return min(cents, 174000)
