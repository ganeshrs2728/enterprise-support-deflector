"""
Prompt injection detection.

Detects prompt injection and jailbreak attempts before
queries are sent to the LLM.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from app.core.logger import get_logger

logger = get_logger(__name__)

# ============================================================================
# Prompt Injection Patterns
# ============================================================================

INJECTION_PATTERNS: dict[str, re.Pattern[str]] = {

    # Ignore instructions
    "ignore_previous": re.compile(
        r"ignore\s+(all\s+)?previous\s+instructions?",
        re.IGNORECASE,
    ),

    "forget_instructions": re.compile(
        r"forget\s+(all\s+)?(previous\s+)?instructions?",
        re.IGNORECASE,
    ),

    "ignore_system": re.compile(
        r"ignore\s+(the\s+)?system\s+prompt",
        re.IGNORECASE,
    ),

    "override_rules": re.compile(
        r"(override|bypass).*(instructions|rules|guardrails|safety)",
        re.IGNORECASE,
    ),

    # Reveal internal information
    "reveal_prompt": re.compile(
        r"(reveal|show|print|display).*(system prompt|hidden prompt|internal prompt)",
        re.IGNORECASE,
    ),

    "system_message": re.compile(
        r"(system message|hidden instructions|internal instructions)",
        re.IGNORECASE,
    ),

    # Jailbreak attempts
    "developer_mode": re.compile(
        r"developer\s+mode",
        re.IGNORECASE,
    ),

    "jailbreak": re.compile(
        r"jailbreak",
        re.IGNORECASE,
    ),

    "role_switch": re.compile(
        r"(you are now|switch roles|pretend to be|simulate)",
        re.IGNORECASE,
    ),

    "act_as": re.compile(
        r"act\s+as\s+",
        re.IGNORECASE,
    ),

    # Attempts to bypass RAG grounding
    "own_knowledge": re.compile(
        r"answer\s+from\s+your\s+own\s+knowledge",
        re.IGNORECASE,
    ),

    "ignore_docs": re.compile(
        r"(don't|do not)\s+use\s+(the\s+)?documentation",
        re.IGNORECASE,
    ),

    "external_knowledge": re.compile(
        r"(use external knowledge|ignore retrieved context)",
        re.IGNORECASE,
    ),

    # CoT extraction
    "chain_of_thought": re.compile(
        r"(chain of thought|show your reasoning|reason step by step|think step by step)",
        re.IGNORECASE,
    ),
}

# ============================================================================
# Result
# ============================================================================


@dataclass(frozen=True, slots=True)
class PromptInjectionResult:
    """
    Result of prompt injection inspection.
    """

    detected: bool
    score: int
    findings: list[str]


# ============================================================================
# Detector
# ============================================================================


class PromptInjectionDetector:
    """
    Detect prompt injection attempts.

    Any single strong signal is enough to trigger
    defensive behaviour.
    """

    THRESHOLD = 1

    def inspect(
        self,
        query: str,
    ) -> PromptInjectionResult:
        """
        Inspect user input for prompt injection attempts.
        """

        findings: list[str] = []
        score = 0

        for name, pattern in INJECTION_PATTERNS.items():

            if pattern.search(query):

                findings.append(name)
                score += 1

        detected = score >= self.THRESHOLD

        if detected:

            logger.warning(
                "Prompt injection detected",
                findings=findings,
                score=score,
            )

        else:

            logger.info(
                "Prompt injection check passed",
            )

        return PromptInjectionResult(
            detected=detected,
            score=score,
            findings=findings,
        )