"""Rule 202 of categories."""


def rule_202(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 202000)
