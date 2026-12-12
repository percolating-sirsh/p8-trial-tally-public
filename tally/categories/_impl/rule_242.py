"""Rule 242 of categories."""


def rule_242(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 242000)
