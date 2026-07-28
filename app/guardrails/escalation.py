"""
Escalation engine.

Determines whether a customer request should be escalated
to a human support engineer.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Literal

from app.core.logger import get_logger

logger = get_logger(__name__)

# ============================================================================
# Sensitive Business Topics
# ============================================================================

SENSITIVE_PATTERNS: dict[str, re.Pattern[str]] = {
    "refund": re.compile(
        r"\brefund\b",
        re.IGNORECASE,
    ),
    "payment_dispute": re.compile(
        r"(payment dispute|chargeback|dispute)",
        re.IGNORECASE,
    ),
    "legal": re.compile(
        r"(legal|court|lawyer|attorney|lawsuit)",
        re.IGNORECASE,
    ),
    "security_incident": re.compile(
    r"(security incident|"
    r"breach|"
    r"hacked|"
    r"compromised|"
    r"credential leak|"
    r"token leak|"
    r"stolen api key|"
    r"compromised api key|"
    r"leaked api key)",
    re.IGNORECASE,
    ),
    "account_deletion": re.compile(
        r"(delete account|delete workspace|permanently remove)",
        re.IGNORECASE,
    ),
}

# ============================================================================
# Result
# ============================================================================

ConfidenceLevel = Literal[
    "High",
    "Medium",
    "Low",
]


@dataclass(frozen=True, slots=True)
class EscalationResult:
    """
    Final escalation decision.
    """

    escalate: bool
    reason: str | None
    matched_rules: list[str]


# ============================================================================
# Engine
# ============================================================================


class EscalationEngine:
    """
    Determines whether a query should be escalated.

    Escalation occurs when:

    - Confidence is Low
    - PII detected
    - Prompt injection detected
    - Sensitive business topics detected
    """

    PRIORITY = [
        "prompt_injection",
        "security_incident",
        "pii_detected",
        "payment_dispute",
        "refund",
        "legal",
        "account_deletion",
        "low_confidence",
    ]

    def evaluate(
        self,
        *,
        query: str,
        confidence: ConfidenceLevel,
        pii_detected: bool,
        prompt_injection: bool,
    ) -> EscalationResult:
        """
        Evaluate escalation rules.
        """

        rules: list[str] = []

        # ------------------------------------------------------------
        # Low confidence
        # ------------------------------------------------------------

        if confidence == "Low":
            rules.append("low_confidence")

        # ------------------------------------------------------------
        # PII
        # ------------------------------------------------------------

        if pii_detected:
            rules.append("pii_detected")

        # ------------------------------------------------------------
        # Prompt Injection
        # ------------------------------------------------------------

        if prompt_injection:
            rules.append("prompt_injection")

        # ------------------------------------------------------------
        # Sensitive Topics
        # ------------------------------------------------------------

        for name, pattern in SENSITIVE_PATTERNS.items():
            if pattern.search(query):
                rules.append(name)

        # Remove duplicates while preserving order
        rules = list(dict.fromkeys(rules))

        # ------------------------------------------------------------
        # Final Decision
        # ------------------------------------------------------------

        escalate = bool(rules)

        reason = None

        if escalate:
            # Choose the highest-priority reason
            for priority in self.PRIORITY:
                if priority in rules:
                    reason = priority
                    break

            logger.warning(
                "Escalation required",
                reason=reason,
                matched_rules=rules,
            )

        return EscalationResult(
            escalate=escalate,
            reason=reason,
            matched_rules=rules,
        )