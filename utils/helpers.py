"""
helpers.py

Utility functions used across the project.
"""

import os


def ensure_directory(path):
    """
    Create directory if it does not exist.
    """

    if not os.path.exists(path):
        os.makedirs(path)


def format_number(number):
    """
    Adds commas to numbers.

    Example:
    15000 -> 15,000
    """

    return f"{number:,}"