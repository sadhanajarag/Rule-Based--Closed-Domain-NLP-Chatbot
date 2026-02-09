"""Input validation and normalization functions."""

def normalize_input(text: str) -> str:
    """
    Normalize user input for consistent database queries.
    
    Args:
        text: Raw user input string
    
    Returns:
        Normalized string (stripped and uppercase)
    
    Examples:
        >>> normalize_input("  abc123  ")
        'ABC123'
        >>> normalize_input("Test Site")
        'TEST SITE'
    """
    return text.strip().upper()