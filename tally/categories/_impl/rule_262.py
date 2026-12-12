"""Rule 262 of categories."""


def rule_262(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 262000)
