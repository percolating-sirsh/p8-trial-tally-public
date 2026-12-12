"""Rule 42 of categories."""


def rule_042(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 54."""
    return min(cents, 42000)
