# """
# Confidence scoring.

# Determines confidence using retrieval quality rather than the
# LLM's own confidence estimate.
# """

# from __future__ import annotations

# from dataclasses import dataclass
# from typing import Literal

# from app.core.logger import get_logger

# logger = get_logger(__name__)

# ConfidenceLevel = Literal[
#     "High",
#     "Medium",
#     "Low",
# ]


# @dataclass(frozen=True, slots=True)
# class ConfidenceResult:
#     score: float
#     level: ConfidenceLevel
#     reasons: list[str]


# class ConfidenceEngine:
#     """
#     Confidence based on retrieval quality.

#     Uses:
#     - Retrieved chunk count
#     - Citation coverage
#     - Presence of supporting evidence

#     Does NOT use raw RRF scores directly because RRF scores are
#     rank-based rather than probability-based.
#     """

#     def evaluate(
#         self,
#         retrieval_scores: list[float],
#         citations: list[str],
#     ) -> ConfidenceResult:

#         reasons: list[str] = []

#         if not retrieval_scores:

#             return ConfidenceResult(
#                 score=0.0,
#                 level="Low",
#                 reasons=[
#                     "No supporting documentation retrieved."
#                 ],
#             )

#         score = 0.0

#         # ------------------------------------------------------
#         # Retrieval coverage
#         # ------------------------------------------------------

#         chunk_count = len(retrieval_scores)

#         if chunk_count >= 5:

#             score += 0.45
#             reasons.append(
#                 "Multiple supporting documents retrieved."
#             )

#         elif chunk_count >= 3:

#             score += 0.30
#             reasons.append(
#                 "Several supporting documents retrieved."
#             )

#         else:

#             score += 0.15
#             reasons.append(
#                 "Limited supporting documentation."
#             )

#         # ------------------------------------------------------
#         # Citation quality
#         # ------------------------------------------------------

#         unique_citations = len(set(citations))

#         if unique_citations >= 3:

#             score += 0.40
#             reasons.append(
#                 "Multiple citations support the answer."
#             )

#         elif unique_citations >= 1:

#             score += 0.25
#             reasons.append(
#                 "Answer contains citations."
#             )

#         else:

#             reasons.append(
#                 "No citations returned."
#             )

#         # ------------------------------------------------------
#         # Retrieval consistency
#         # ------------------------------------------------------

#         if retrieval_scores:

#             score += 0.15

#             reasons.append(
#                 "Relevant documents were retrieved."
#             )

#         score = min(score, 1.0)

#         if score >= 0.80:

#             level: ConfidenceLevel = "High"

#         elif score >= 0.55:

#             level = "Medium"

#         else:

#             level = "Low"

#         logger.info(
#             "Confidence evaluated",
#             score=round(score, 3),
#             level=level,
#         )

#         return ConfidenceResult(
#             score=round(score, 3),
#             level=level,
#             reasons=reasons,
#         )

"""
Confidence scoring.

Determines confidence using retrieval quality together with
the generated answer.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from app.core.logger import get_logger

logger = get_logger(__name__)

ConfidenceLevel = Literal[
    "High",
    "Medium",
    "Low",
]

UNSUPPORTED_RESPONSE = (
    "the requested information cannot be determined "
    "from our current documentation."
)


@dataclass(frozen=True, slots=True)
class ConfidenceResult:
    score: float
    level: ConfidenceLevel
    reasons: list[str]


class ConfidenceEngine:
    """
    Confidence based on:

    - Generated answer
    - Retrieval coverage
    - Citation coverage

    The engine does NOT trust the LLM's self-reported confidence,
    but it does recognise the application's deterministic
    unsupported response.
    """

    def evaluate(
        self,
        *,
        answer: str,
        retrieval_scores: list[float],
        citations: list[str],
    ) -> ConfidenceResult:

        answer_lower = answer.lower().strip()

        # ------------------------------------------------------
        # Unsupported response
        # ------------------------------------------------------

        if UNSUPPORTED_RESPONSE in answer_lower:

            logger.info(
                "Unsupported response detected."
            )

            return ConfidenceResult(
                score=0.20,
                level="Low",
                reasons=[
                    "Documentation does not contain sufficient information."
                ],
            )

        reasons: list[str] = []

        if not retrieval_scores:

            return ConfidenceResult(
                score=0.0,
                level="Low",
                reasons=[
                    "No supporting documentation retrieved."
                ],
            )

        score = 0.0

        # ------------------------------------------------------
        # Retrieval coverage
        # ------------------------------------------------------

        chunk_count = len(retrieval_scores)

        if chunk_count >= 5:

            score += 0.45

            reasons.append(
                "Multiple supporting documents retrieved."
            )

        elif chunk_count >= 3:

            score += 0.30

            reasons.append(
                "Several supporting documents retrieved."
            )

        else:

            score += 0.15

            reasons.append(
                "Limited supporting documentation."
            )

        # ------------------------------------------------------
        # Citation quality
        # ------------------------------------------------------

        unique_citations = len(set(citations))

        if unique_citations >= 3:

            score += 0.40

            reasons.append(
                "Multiple citations support the answer."
            )

        elif unique_citations >= 1:

            score += 0.25

            reasons.append(
                "Answer contains citations."
            )

        else:

            reasons.append(
                "No citations returned."
            )

        # ------------------------------------------------------
        # Retrieval consistency
        # ------------------------------------------------------

        score += 0.15

        reasons.append(
            "Relevant documents were retrieved."
        )

        score = min(score, 1.0)

        if score >= 0.80:

            level: ConfidenceLevel = "High"

        elif score >= 0.55:

            level = "Medium"

        else:

            level = "Low"

        logger.info(
            "Confidence evaluated",
            score=round(score, 3),
            level=level,
        )

        return ConfidenceResult(
            score=round(score, 3),
            level=level,
            reasons=reasons,
        )