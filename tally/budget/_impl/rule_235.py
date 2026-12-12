"""Rule 235 of budget."""


def rule_235(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 235000)
