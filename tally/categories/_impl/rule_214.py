"""Rule 214 of categories."""


def rule_214(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 214000)
