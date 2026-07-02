"""
regex_patterns.py

Contains all regex patterns used to detect
sensitive information.

Keeping them in one place makes the project
easy to maintain.
"""

# -----------------------------
# Email
# -----------------------------
EMAIL_PATTERN = (
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
)

# -----------------------------
# Indian Phone Number
# -----------------------------
PHONE_PATTERN = (
    r"(?:\+91[\-\s]?)?[6-9]\d{9}\b"
)

# -----------------------------
# PAN Number
# Example: ABCDE1234F
# -----------------------------
PAN_PATTERN = (
    r"\b[A-Z]{5}[0-9]{4}[A-Z]{1}\b"
)

# -----------------------------
# Aadhaar Number
# Example:
# 123412341234
# 1234 1234 1234
# -----------------------------
AADHAAR_PATTERN = (
    r"\b\d{4}\s?\d{4}\s?\d{4}\b"
)

# -----------------------------
# Credit Card
# -----------------------------
CREDIT_CARD_PATTERN = (
    r"\b(?:\d[ -]*?){13,16}\b"
)

# -----------------------------
# Bank Account
# -----------------------------
BANK_ACCOUNT_PATTERN = (
    r"\b\d{9,18}\b"
)

# -----------------------------
# IFSC Code
# Example:
# SBIN0001234
# -----------------------------
IFSC_PATTERN = (
    r"\b[A-Z]{4}0[A-Z0-9]{6}\b"
)

# -----------------------------
# Employee ID
# Examples:
# EMP1001
# EMP-1001
# EMP_1001
# -----------------------------
EMPLOYEE_ID_PATTERN = (
    r"\bEMP[-_]?\d+\b"
)

# -----------------------------
# API Keys
# -----------------------------
API_KEY_PATTERN = (
    r"(?i)(api[_-]?key|secret[_-]?key)\s*[:=]\s*[A-Za-z0-9_\-]+"
)

# -----------------------------
# Password
# -----------------------------
PASSWORD_PATTERN = (
    r"(?i)(password|passwd|pwd)\s*[:=]\s*\S+"
)