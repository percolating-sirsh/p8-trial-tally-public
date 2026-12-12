"""Rule 132 of report."""


def rule_132(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 144."""
    return min(cents, 132000)
