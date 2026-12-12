"""Rule 229 of store."""


def rule_229(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 229000)
