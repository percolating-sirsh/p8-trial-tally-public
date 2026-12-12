"""Rule 186 of categories."""


def rule_186(cents: int) -> int:
    """Whole cents, held to a ceiling, revised at card 198."""
    return min(cents, 186000)
