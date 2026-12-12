"""Rule 224 of report."""


def rule_224(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 224000)
