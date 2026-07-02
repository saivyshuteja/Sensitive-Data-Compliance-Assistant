"""
classifier.py

Calculates overall document risk.
"""


class RiskClassifier:

    def __init__(self):

        self.weights = {

            "emails": 2,

            "phones": 2,

            "employee_ids": 3,

            "bank_accounts": 5,

            "ifsc_codes": 3,

            "pan_numbers": 8,

            "aadhaar_numbers": 10,

            "credit_cards": 10,

            "passwords": 12,

            "api_keys": 12,

            "confidential_keywords": 2
        }

    def classify(self, detection_results):

        score = 0

        breakdown = {}

        for category, weight in self.weights.items():

            count = len(detection_results.get(category, []))

            points = count * weight

            breakdown[category] = {

                "count": count,

                "weight": weight,

                "points": points

            }

            score += points

        if score <= 15:

            risk = "LOW"

        elif score <= 35:

            risk = "MEDIUM"

        else:

            risk = "HIGH"

        return {

            "risk": risk,

            "score": score,

            "breakdown": breakdown

        }