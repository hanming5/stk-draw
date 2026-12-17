"""
Utilities for text
==================


This module defines functions for writing text shown in the app, such as
tooltips and notifications.
"""

import re

# Words that class names split with a capital letter
JOINED_WORDS = {
    "non linear": "nonlinear",
    "bi dentate": "bidentate",
    "mono dentate": "monodentate",
}


def class_name_text(name: str, capitalize: bool = True) -> str:
    """
    Readable text for a class name: "PrimaryAmino" -> "Primary amino", or
    "primary amino" if not `capitalize` (for use within a sentence).
    """
    # Add a space before each capital letter except the first
    text = re.sub(r"(?<!^)(?=[A-Z])", " ", name).lower()
    for split, joined in JOINED_WORDS.items():
        text = text.replace(split, joined)
    return text.capitalize() if capitalize else text


def join_words(words: list[str]) -> str:
    """Join words as in a sentence: "a", "a and b", "a, b, and c"."""
    if len(words) == 1:
        return words[0]
    if len(words) == 2:
        return f"{words[0]} and {words[1]}"
    return f"{', '.join(words[:-1])}, and {words[-1]}"
