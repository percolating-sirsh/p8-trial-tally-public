"""Rule 161 of store."""


def rule_161(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 161000)
