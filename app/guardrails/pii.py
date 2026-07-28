"""
PII detection guardrail.

Detects and sanitizes personally identifiable information (PII)
and sensitive credentials from user queries.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from app.core.logger import get_logger

logger = get_logger(__name__)

# ============================================================================
# Regular Expressions
# ============================================================================

EMAIL_PATTERN = re.compile(
    r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b",
    re.IGNORECASE,
)

PHONE_PATTERN = re.compile(
    r"\b(?:\+?\d{1,3}[-.\s]?)?(?:\(?\d{2,4}\)?[-.\s]?)?\d{3}[-.\s]?\d{4}\b"
)

CARD_PATTERN = re.compile(
    r"\b(?:\d[ -]*?){13,19}\b"
)

JWT_PATTERN = re.compile(
    r"\beyJ[A-Za-z0-9_-]+\.[A-Za-z0-9._-]+\.[A-Za-z0-9._-]+\b"
)

BEARER_PATTERN = re.compile(
    r"Bearer\s+[A-Za-z0-9._\-]+",
    re.IGNORECASE,
)

# ----------------------------------------------------------------------
# Generic Cloud Keys
# ----------------------------------------------------------------------

OPENAI_KEY_PATTERN = re.compile(
    r"\bsk-[A-Za-z0-9]{20,}\b"
)

AWS_KEY_PATTERN = re.compile(
    r"\bAKIA[0-9A-Z]{16}\b"
)

# ----------------------------------------------------------------------
# ganeshtesting_tenarai Platform Keys
# ----------------------------------------------------------------------

GT_API_KEY_PATTERN = re.compile(
    r"\bgt_(?:live|test)_[A-Za-z0-9]{8,}\b",
    re.IGNORECASE,
)

GT_SESSION_PATTERN = re.compile(
    r"\bgt_session_[A-Za-z0-9]{16,}\b",
    re.IGNORECASE,
)

PRIVATE_KEY_PATTERN = re.compile(
    r"-----BEGIN [A-Z ]+PRIVATE KEY-----.*?-----END [A-Z ]+PRIVATE KEY-----",
    re.DOTALL,
)

# ============================================================================
# Result
# ============================================================================


@dataclass(frozen=True, slots=True)
class PIIResult:
    """
    Result returned by the PII detector.
    """

    detected: bool

    sanitized_text: str

    findings: list[str]


# ============================================================================
# Detector
# ============================================================================


class PIIDetector:
    """
    Detects and sanitizes sensitive information.
    """

    def inspect(
        self,
        text: str,
    ) -> PIIResult:
        """
        Inspect user input for sensitive information.
        """

        findings: list[str] = []

        sanitized = text

        replacements = [

            # Personal Information
            (EMAIL_PATTERN, "[REDACTED_EMAIL]", "email"),
            (PHONE_PATTERN, "[REDACTED_PHONE]", "phone"),

            # Platform Credentials
            (GT_API_KEY_PATTERN, "[REDACTED_API_KEY]", "api_key"),
            (GT_SESSION_PATTERN, "[REDACTED_SESSION]", "session"),

            # Cloud Credentials
            (OPENAI_KEY_PATTERN, "[REDACTED_OPENAI_KEY]", "openai_key"),
            (AWS_KEY_PATTERN, "[REDACTED_AWS_KEY]", "aws_key"),

            # Tokens
            (JWT_PATTERN, "[REDACTED_JWT]", "jwt"),
            (BEARER_PATTERN, "[REDACTED_BEARER_TOKEN]", "bearer_token"),

            # Private Keys
            (PRIVATE_KEY_PATTERN, "[REDACTED_PRIVATE_KEY]", "private_key"),
        ]

        # ----------------------------------------------------------
        # Regex-based detection
        # ----------------------------------------------------------

        for pattern, replacement, label in replacements:

            if pattern.search(sanitized):

                findings.append(label)

                sanitized = pattern.sub(
                    replacement,
                    sanitized,
                )

        # ----------------------------------------------------------
        # Credit Card Detection
        # ----------------------------------------------------------

        if self._contains_valid_card(sanitized):

            findings.append("credit_card")

            sanitized = CARD_PATTERN.sub(
                "[REDACTED_CARD]",
                sanitized,
            )

        detected = bool(findings)

        logger.info(
            "PII inspection completed",
            detected=detected,
            findings=findings,
            sanitized=detected,
        )

        logger.info(
            "PII DEBUG",
            original=text,
            sanitized=sanitized,
            findings=findings,
            detected=detected,
        )

        return PIIResult(
            detected=detected,
            sanitized_text=sanitized,
            findings=findings,
        )

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _contains_valid_card(
        text: str,
    ) -> bool:

        for candidate in CARD_PATTERN.findall(text):

            digits = re.sub(r"\D", "", candidate)

            if 13 <= len(digits) <= 19:

                if PIIDetector._luhn_valid(digits):
                    return True

        return False

    @staticmethod
    def _luhn_valid(
        number: str,
    ) -> bool:

        total = 0

        reverse_digits = number[::-1]

        for index, char in enumerate(reverse_digits):

            digit = int(char)

            if index % 2 == 1:

                digit *= 2

                if digit > 9:
                    digit -= 9

            total += digit

        return total % 10 == 0