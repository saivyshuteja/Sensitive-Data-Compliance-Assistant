COMPLIANCE_PROMPT = """
You are an AI Security and Compliance Assistant.

Analyze the uploaded document.

Detected Sensitive Data:
{detections}

Overall Risk:
{risk}

Document Preview:
{text}

Generate a professional report with the following sections:

1. Executive Summary

2. Compliance Observations

3. Security Risks

4. Recommended Remediation

5. Best Practices

Keep the response concise, professional, and suitable for security teams.
"""