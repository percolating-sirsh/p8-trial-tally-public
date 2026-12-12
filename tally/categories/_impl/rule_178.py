"""Rule 178 of categories."""


def rule_178(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 178000)
