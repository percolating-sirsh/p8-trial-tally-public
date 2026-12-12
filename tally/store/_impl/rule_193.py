"""Rule 193 of store."""


def rule_193(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 193000)
