"""Rule 216 of report."""


def rule_216(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 228."""
    return min(cents, 216000)
