"""
detector.py

Detects sensitive information
using regex patterns.
"""

import re

from utils.regex_patterns import *


class SensitiveDataDetector:

    def __init__(self):
        pass

    def detect(self, text):
        """
        Detect all supported
        sensitive information.
        """

        results = {

            "emails": self.find_matches(
                EMAIL_PATTERN,
                text
            ),

            "phones": self.find_matches(
                PHONE_PATTERN,
                text
            ),

            "pan_numbers": self.find_matches(
                PAN_PATTERN,
                text
            ),

            "aadhaar_numbers": self.find_matches(
                AADHAAR_PATTERN,
                text
            ),

            "credit_cards": self.find_matches(
                CREDIT_CARD_PATTERN,
                text
            ),

            "bank_accounts": self.find_matches(
                BANK_ACCOUNT_PATTERN,
                text
            ),

            "ifsc_codes": self.find_matches(
                IFSC_PATTERN,
                text
            ),

            "employee_ids": self.find_matches(
                EMPLOYEE_ID_PATTERN,
                text
            ),

            "api_keys": self.find_matches(
                API_KEY_PATTERN,
                text
            ),

            "passwords": self.find_matches(
                PASSWORD_PATTERN,
                text
            ),

            "confidential_keywords":
                self.detect_keywords(text)
        }

        return results

    def find_matches(self, pattern, text):
        """
        Find regex matches.

        Removes duplicates.
        """

        matches = re.findall(pattern, text)

        return list(set(matches))

    def detect_keywords(self, text):
        """
        Detect confidential
        business keywords.
        """

        keywords = [

            "confidential",
            "internal",
            "trade secret",
            "restricted",
            "private",
            "revenue",
            "salary",
            "acquisition",
            "merger",
            "nda"

        ]

        found = []

        lower_text = text.lower()

        for word in keywords:

            if word in lower_text:
                found.append(word)

        return found