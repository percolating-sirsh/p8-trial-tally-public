"""Rule 97 of store."""


def rule_097(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 97000)
