"""Rule 226 of categories."""


def rule_226(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 226000)
