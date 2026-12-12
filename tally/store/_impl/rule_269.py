"""Rule 269 of store."""


def rule_269(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 269000)
