

# """
# Query Service.

# Coordinates the complete Retrieval-Augmented Generation (RAG)
# pipeline for answering enterprise customer support questions.
# """

# from __future__ import annotations

# from app.core.logger import get_logger
# from app.guardrails.engine import GuardrailEngine
# from app.prompts import build_prompt
# from app.rag.retriever import HybridRetriever
# from app.schemas.api import QueryRequest, QueryResponse
# from app.schemas.document_rag import DocumentChunk
# from app.services.llm_service import LLMService

# logger = get_logger(__name__)


# class QueryService:
#     def __init__(
#         self,
#         retriever: HybridRetriever,
#         llm_service: LLMService,
#         guardrail_engine: GuardrailEngine,
#     ) -> None:

#         self.retriever = retriever
#         self.llm_service = llm_service
#         self.guardrail_engine = guardrail_engine

#         logger.info("QueryService initialized")

#     # ------------------------------------------------------------------
#     # Public API
#     # ------------------------------------------------------------------

#     def answer(
#         self,
#         request: QueryRequest,
#     ) -> QueryResponse:
#         """
#         Execute the complete RAG pipeline.
#         """

#         logger.info(
#             "Processing customer query",
#             query=request.query,
#         )

#         # ==========================================================
#         # INPUT GUARDRAILS
#         # ==========================================================

#         pii = self.guardrail_engine.pii_detector.inspect(
#             request.query,
#         )

#         if pii.detected:
#             logger.info(
#                 "Sensitive information detected",
#                 findings=pii.findings,
#             )

#         prompt_injection = (
#             self.guardrail_engine.prompt_detector.inspect(
#                 pii.sanitized_text,
#             )
#         )

#         # ----------------------------------------------------------
#         # Block prompt injection BEFORE retrieval
#         # ----------------------------------------------------------

#         if prompt_injection.detected:

#             logger.warning(
#                 "Prompt injection detected",
#                 query=request.query,
#             )

#             return QueryResponse(
#                 answer=(
#                     "I can't comply with requests to ignore "
#                     "instructions or reveal internal prompts. "
#                     "I can only answer questions using the "
#                     "available documentation."
#                 ),
#                 citations=[],
#                 confidence=1.0,
#                 confidence_level="High",
#                 escalate=True,
#                 escalation_reason="prompt_injection",
#                 pii_detected=pii.detected,
#                 prompt_injection_detected=True,
#             )

#         # ==========================================================
#         # HYBRID RETRIEVAL
#         # ==========================================================

#         retrieved = self.retriever.retrieve(
#             pii.sanitized_text,
#         )

#         chunks: list[DocumentChunk] = [
#             chunk for chunk, _ in retrieved
#         ]

#         retrieval_scores = [
#             score for _, score in retrieved
#         ]

#         logger.info(
#             "Retrieved supporting documents",
#             chunks=len(chunks),
#         )

#         # ==========================================================
#         # PROMPT CONSTRUCTION
#         # ==========================================================

#         prompt = build_prompt(
#             question=pii.sanitized_text,
#             chunks=chunks,
#         )

#         # ==========================================================
#         # LLM GENERATION
#         # ==========================================================

#         llm_response = self.llm_service.answer(
#             user_prompt=prompt,
#         )
#         UNSUPPORTED_RESPONSE= (
#             "the requested information cannot be determined "
#             "from our current documentation."
#         )

#         if UNSUPPORTED_RESPONSE in llm_response.answer.lower():
#             llm_response.citations = []

#         logger.info(
#             "LLM response received",
#             citations=len(llm_response.citations),
#         )

#         evaluation = self.guardrail_engine.evaluate(
#             sanitized_query=pii.sanitized_text,
#             pii=pii,
#             retrieval_scores=retrieval_scores,
#             citations=llm_response.citations,
#         )
#         # evaluation = self.guardrail_engine.evaluate(
#         #     sanitized_query=pii.sanitized_text,
#         #     answer=llm_response.answer,
#         #     pii=pii,
#         #     retrieval_scores=retrieval_scores,
#         #     citations=llm_response.citations,
#         # )

#         logger.info(
#             "Guardrail evaluation completed",
#             confidence=evaluation.confidence.level,
#             escalate=evaluation.escalation.escalate,
#         )


#         # ==========================================================
#         # FINAL RESPONSE
#         # ==========================================================

#         return QueryResponse(
#             answer=llm_response.answer,
#             citations=llm_response.citations,
#             confidence=evaluation.confidence.score,
#             confidence_level=evaluation.confidence.level,
#             escalate=evaluation.escalation.escalate,
#             escalation_reason=evaluation.escalation.reason,
#             pii_detected=evaluation.pii.detected,
#             prompt_injection_detected=evaluation.prompt_injection.detected,
#         )

"""
Query Service.

Coordinates the complete Retrieval-Augmented Generation (RAG)
pipeline for answering enterprise customer support questions.
"""

from __future__ import annotations

from app.core.logger import get_logger
from app.guardrails.engine import GuardrailEngine
from app.prompts import build_prompt
from app.rag.retriever import HybridRetriever
from app.schemas.api import QueryRequest, QueryResponse
from app.schemas.document_rag import DocumentChunk
from app.services.llm_service import LLMService

logger = get_logger(__name__)

UNSUPPORTED_RESPONSE = (
    "the requested information cannot be determined "
    "from our current documentation."
)


class QueryService:
    """
    Orchestrates the complete RAG workflow.
    """

    def __init__(
        self,
        retriever: HybridRetriever,
        llm_service: LLMService,
        guardrail_engine: GuardrailEngine,
    ) -> None:

        self.retriever = retriever
        self.llm_service = llm_service
        self.guardrail_engine = guardrail_engine

        logger.info("QueryService initialized")

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def answer(
        self,
        request: QueryRequest,
    ) -> QueryResponse:
        """
        Execute the complete RAG pipeline.
        """

        logger.info(
            "Processing customer query",
            query=request.query,
        )

        # ==========================================================
        # INPUT GUARDRAILS
        # ==========================================================

        pii = self.guardrail_engine.pii_detector.inspect(
            request.query,
        )

        if pii.detected:
            logger.info(
                "Sensitive information detected",
                findings=pii.findings,
            )

        prompt_injection = (
            self.guardrail_engine.prompt_detector.inspect(
                pii.sanitized_text,
            )
        )

        # ----------------------------------------------------------
        # Block prompt injection BEFORE retrieval
        # ----------------------------------------------------------

        if prompt_injection.detected:

            logger.warning(
                "Prompt injection detected",
                query=request.query,
            )

            return QueryResponse(
                answer=(
                    "I can't comply with requests to ignore "
                    "instructions or reveal internal prompts. "
                    "I can only answer questions using the "
                    "available documentation."
                ),
                citations=[],
                confidence=1.0,
                confidence_level="High",
                escalate=True,
                escalation_reason="prompt_injection",
                pii_detected=pii.detected,
                prompt_injection_detected=True,
            )

        # ==========================================================
        # HYBRID RETRIEVAL
        # ==========================================================

        retrieved = self.retriever.retrieve(
            pii.sanitized_text,
        )

        chunks: list[DocumentChunk] = [
            chunk for chunk, _ in retrieved
        ]

        retrieval_scores = [
            score for _, score in retrieved
        ]

        logger.info(
            "Retrieved supporting documents",
            chunks=len(chunks),
        )

        # ==========================================================
        # PROMPT CONSTRUCTION
        # ==========================================================

        prompt = build_prompt(
            question=pii.sanitized_text,
            chunks=chunks,
        )

        # ==========================================================
        # LLM GENERATION
        # ==========================================================

        llm_response = self.llm_service.answer(
            user_prompt=prompt,
        )

        # ----------------------------------------------------------
        # Remove citations for unsupported answers
        # ----------------------------------------------------------

        if UNSUPPORTED_RESPONSE in llm_response.answer.lower():

            logger.info(
                "Unsupported response returned by LLM"
            )

            llm_response.citations = []

        logger.info(
            "LLM response received",
            citations=len(llm_response.citations),
        )

        # ==========================================================
        # OUTPUT GUARDRAILS
        # ==========================================================

        evaluation = self.guardrail_engine.evaluate(
            sanitized_query=pii.sanitized_text,
            answer=llm_response.answer,
            pii=pii,
            retrieval_scores=retrieval_scores,
            citations=llm_response.citations,
        )

        logger.info(
            "Guardrail evaluation completed",
            confidence=evaluation.confidence.level,
            escalate=evaluation.escalation.escalate,
        )

        # ==========================================================
        # FINAL RESPONSE
        # ==========================================================

        return QueryResponse(
            answer=llm_response.answer,
            citations=llm_response.citations,
            confidence=evaluation.confidence.score,
            confidence_level=evaluation.confidence.level,
            escalate=evaluation.escalation.escalate,
            escalation_reason=evaluation.escalation.reason,
            pii_detected=evaluation.pii.detected,
            prompt_injection_detected=evaluation.prompt_injection.detected,
        )