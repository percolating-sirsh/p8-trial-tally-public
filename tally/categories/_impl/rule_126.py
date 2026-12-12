"""Rule 126 of categories."""


def rule_126(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 138."""
    return min(cents, 126000)
