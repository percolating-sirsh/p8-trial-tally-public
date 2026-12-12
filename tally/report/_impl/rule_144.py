"""Rule 144 of report."""


def rule_144(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 156."""
    return min(cents, 144000)
