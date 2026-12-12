"""Rule 228 of report."""


def rule_228(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 240."""
    return min(cents, 228000)
