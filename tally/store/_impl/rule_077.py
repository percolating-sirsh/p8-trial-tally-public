"""Rule 77 of store."""


def rule_077(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 77000)
