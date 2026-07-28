# """
# Guardrail orchestration engine.

# Coordinates all guardrail components and returns a single
# evaluation result.
# """

# from __future__ import annotations

# from dataclasses import dataclass

# from app.core.logger import get_logger
# from app.guardrails.confidence import (
#     ConfidenceEngine,
#     ConfidenceLevel,
#     ConfidenceResult,
# )
# from app.guardrails.escalation import (
#     EscalationEngine,
#     EscalationResult,
# )
# from app.guardrails.pii import (
#     PIIDetector,
#     PIIResult,
# )
# from app.guardrails.prompt_injection import (
#     PromptInjectionDetector,
#     PromptInjectionResult,
# )

# logger = get_logger(__name__)


# # ============================================================================
# # Final Result
# # ============================================================================


# @dataclass(frozen=True, slots=True)
# class GuardrailEvaluation:
#     """
#     Final guardrail evaluation returned to the application.
#     """

#     sanitized_query: str

#     confidence: ConfidenceResult

#     pii: PIIResult

#     prompt_injection: PromptInjectionResult

#     escalation: EscalationResult


# # ============================================================================
# # Engine
# # ============================================================================


# class GuardrailEngine:
#     """
#     Coordinates every guardrail component.
#     """

#     def __init__(self) -> None:

#         self.pii_detector = PIIDetector()

#         self.prompt_detector = PromptInjectionDetector()

#         self.confidence_engine = ConfidenceEngine()

#         self.escalation_engine = EscalationEngine()

#     # ------------------------------------------------------------------

#     def evaluate(
#         self,
#         *,
#         query: str,
#         retrieval_scores : list[float],
#         citations: list[str],
#     ) -> GuardrailEvaluation:
#         """
#         Execute every guardrail.

#         Parameters
#         ----------
#         query
#             Customer query.

#         retrieval_scores
#             Scores returned by hybrid retrieval.

#         citations
#             Citations returned by the LLM.

#         Returns
#         -------
#         GuardrailEvaluation
#         """

#         logger.info(
#             "Running guardrail evaluation",
#         )

#         # ----------------------------------------------------------
#         # PII
#         # ----------------------------------------------------------

#         pii = self.pii_detector.inspect(
#             query
#         )

#         # ----------------------------------------------------------
#         # Prompt Injection
#         # ----------------------------------------------------------

#         injection = self.prompt_detector.inspect(
#             pii.sanitized_text
#         )

#         # ----------------------------------------------------------
#         # Confidence
#         # ----------------------------------------------------------

#         confidence = (
#             self.confidence_engine.evaluate(
#                 retrieval_scores=retrieval_scores,
#                 citations=citations,
#             )
#         )

#         # ----------------------------------------------------------
#         # Escalation
#         # ----------------------------------------------------------

#         escalation = (
#             self.escalation_engine.evaluate(
#                 query=pii.sanitized_text,
#                 confidence=confidence.level,
#                 pii_detected=pii.detected,
#                 prompt_injection=injection.detected,
#             )
#         )

#         logger.info(
#             "Guardrails completed",
#             confidence=confidence.level,
#             escalate=escalation.escalate,
#         )

#         return GuardrailEvaluation(
#             sanitized_query=pii.sanitized_text,
#             confidence=confidence,
#             pii=pii,
#             prompt_injection=injection,
#             escalation=escalation,
#         )

"""
Guardrail orchestration engine.

Coordinates all guardrail components and returns a single
evaluation result.
"""

from __future__ import annotations

from dataclasses import dataclass

from app.core.logger import get_logger
from app.guardrails.confidence import (
    ConfidenceEngine,
    ConfidenceResult,
)
from app.guardrails.escalation import (
    EscalationEngine,
    EscalationResult,
)
from app.guardrails.pii import (
    PIIDetector,
    PIIResult,
)
from app.guardrails.prompt_injection import (
    PromptInjectionDetector,
    PromptInjectionResult,
)

logger = get_logger(__name__)


# ============================================================================
# Final Result
# ============================================================================


@dataclass(frozen=True, slots=True)
class GuardrailEvaluation:
    """
    Final guardrail evaluation returned to the application.
    """

    sanitized_query: str
    confidence: ConfidenceResult
    pii: PIIResult
    prompt_injection: PromptInjectionResult
    escalation: EscalationResult


# ============================================================================
# Engine
# ============================================================================


class GuardrailEngine:
    """
    Coordinates every guardrail component.
    """

    def __init__(self) -> None:

        self.pii_detector = PIIDetector()
        self.prompt_detector = PromptInjectionDetector()
        self.confidence_engine = ConfidenceEngine()
        self.escalation_engine = EscalationEngine()

    # ------------------------------------------------------------------

    def evaluate(
        self,
        *,
        sanitized_query: str,
        pii: PIIResult,
        retrieval_scores: list[float],
        citations: list[str],
    ) -> GuardrailEvaluation:
        """
        Execute output guardrails.

        Parameters
        ----------
        sanitized_query
            Query after PII has already been removed.

        pii
            Result returned by the initial PII detector.

        retrieval_scores
            Scores returned by hybrid retrieval.

        citations
            Citations returned by the LLM.

        Returns
        -------
        GuardrailEvaluation
        """

        logger.info(
            "Running guardrail evaluation",
        )

        # ----------------------------------------------------------
        # Prompt Injection
        # ----------------------------------------------------------

        injection = self.prompt_detector.inspect(
            sanitized_query,
        )

        # ----------------------------------------------------------
        # Confidence
        # ----------------------------------------------------------

        confidence = self.confidence_engine.evaluate(
            retrieval_scores=retrieval_scores,
            citations=citations,
        )

        # ----------------------------------------------------------
        # Escalation
        # ----------------------------------------------------------

        escalation = self.escalation_engine.evaluate(
            query=sanitized_query,
            confidence=confidence.level,
            pii_detected=pii.detected,
            prompt_injection=injection.detected,
        )

        logger.info(
            "Guardrails completed",
            confidence=confidence.level,
            escalate=escalation.escalate,
        )

        return GuardrailEvaluation(
            sanitized_query=sanitized_query,
            confidence=confidence,
            pii=pii,
            prompt_injection=injection,
            escalation=escalation,
        )