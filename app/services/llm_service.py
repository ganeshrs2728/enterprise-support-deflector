"""
LLM service.

Provides a unified interface for grounded generation using
OpenAI, Anthropic or Ollama.

The service is responsible only for interacting with the model.
Prompt construction is handled separately by app.prompts.
"""

from __future__ import annotations

import json
import time
from typing import Any

import ollama
# from anthropic import Anthropic
# from openai import OpenAI

from app.core.config import settings
from app.core.logger import get_logger
from app.prompts import SYSTEM_PROMPT
from app.schemas.document_rag import LLMResponse

logger = get_logger(__name__)


class LLMService:
    """
    Unified interface for all supported LLM providers.
    """

    MAX_RETRIES = 3

    def __init__(self) -> None:

        self.provider = settings.llm_provider

        self._openai_client = (
            OpenAI(api_key=settings.openai_api_key)
            if self.provider == "openai"
            else None
        )

        self._anthropic_client = (
            Anthropic(api_key=settings.anthropic_api_key)
            if self.provider == "anthropic"
            else None
        )

        self._ollama_client = (
            ollama.Client(host=settings.ollama_base_url)
            if self.provider == "ollama"
            else None
        )

    # ------------------------------------------------------------------ #
    # Public API
    # ------------------------------------------------------------------ #

    def answer(
        self,
        user_prompt: str,
    ) -> LLMResponse:
        """
        Execute grounded generation.

        Parameters
        ----------
        user_prompt
            Prompt created by prompt_builder.py

        Returns
        -------
        LLMResponse
        """

        logger.info(
            "Calling LLM",
            provider=self.provider,
        )

        start = time.perf_counter()

        last_error: Exception | None = None

        for attempt in range(1, self.MAX_RETRIES + 1):

            try:

                if self.provider == "openai":
                    payload = self._call_openai(user_prompt)

                elif self.provider == "anthropic":
                    payload = self._call_anthropic(user_prompt)

                else:
                    payload = self._call_ollama(user_prompt)

                response = self._parse_response(payload)

                elapsed = (
                    time.perf_counter() - start
                ) * 1000

                logger.info(
                    "LLM completed",
                    provider=self.provider,
                    latency_ms=round(elapsed, 2),
                )

                return response

            except Exception as exc:

                last_error = exc

                logger.warning(
                    "LLM attempt failed",
                    provider=self.provider,
                    attempt=attempt,
                    error=str(exc),
                )

        raise RuntimeError(
            "LLM request failed after retries."
        ) from last_error

    # ------------------------------------------------------------------ #
    # OpenAI
    # ------------------------------------------------------------------ #

    def _call_openai(
        self,
        user_prompt: str,
    ) -> str:

        if self._openai_client is None:
            raise RuntimeError(
                "OpenAI client not configured."
            )

        response = self._openai_client.chat.completions.create(
            model=settings.openai_model,
            temperature=0,
            response_format={
                "type": "json_object"
            },
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT,
                },
                {
                    "role": "user",
                    "content": user_prompt,
                },
            ],
        )

        content = response.choices[0].message.content

        if not content:
            raise RuntimeError(
                "OpenAI returned empty content."
            )

        return content

    # ------------------------------------------------------------------ #
    # Ollama
    # ------------------------------------------------------------------ #

    def _call_ollama(
        self,
        user_prompt: str,
    ) -> str:

        if self._ollama_client is None:
            raise RuntimeError(
                "Ollama client not configured."
            )
        response = self._ollama_client.chat(
            model=settings.ollama_model,
            format="json",
            options={
                "temperature": 0,
            },
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT,
                },
                {
                    "role": "user",
                    "content": user_prompt,
                },
            ],
        )

        print("=" * 80)
        print(type(response))
        print(response)
        print("=" * 80)

        content = response["message"]["content"]

        print("=" * 80)
        print(content)
        print("=" * 80)

        return content

        # response = self._ollama_client.chat(
        #     model=settings.ollama_model,
        #     format="json",
        #     options={
        #         "temperature": 0,
        #     },
        #     messages=[
        #         {
        #             "role": "system",
        #             "content": SYSTEM_PROMPT,
        #         },
        #         {
        #             "role": "user",
        #             "content": user_prompt,
        #         },
        #     ],
        # )

        # return response["message"]["content"]

    # ------------------------------------------------------------------ #
    # Anthropic
    # ------------------------------------------------------------------ #

    def _call_anthropic(
        self,
        user_prompt: str,
    ) -> str:

        if self._anthropic_client is None:
            raise RuntimeError(
                "Anthropic client not configured."
            )

        response = self._anthropic_client.messages.create(
            model=settings.anthropic_model,
            system=SYSTEM_PROMPT,
            temperature=0,
            max_tokens=800,
            messages=[
                {
                    "role": "user",
                    "content": user_prompt,
                }
            ],
        )

        text = "\n".join(
            block.text
            for block in response.content
            if getattr(block, "type", "") == "text"
        )

        if not text:
            raise RuntimeError(
                "Anthropic returned empty content."
            )

        return text

    # ------------------------------------------------------------------ #
    # Helpers
    # ------------------------------------------------------------------ #

    @staticmethod
    def _clean_json(
        payload: str,
    ) -> str:
        """
        Remove Markdown code fences.
        """

        payload = payload.strip()

        if payload.startswith("```json"):
            payload = payload[7:]

        if payload.startswith("```"):
            payload = payload[3:]

        if payload.endswith("```"):
            payload = payload[:-3]

        return payload.strip()

    def _parse_response(
        self,
        payload: str,
    ) -> LLMResponse:

        print("\n\nRAW PAYLOAD")
        print(payload)
        print("\n")

        payload = self._clean_json(payload)

        parsed = json.loads(payload)

        print(parsed)

        return LLMResponse.model_validate(parsed)

    # def _parse_response(
    #     self,
    #     payload: str,
    # ) -> LLMResponse:

    #     payload = self._clean_json(payload)

    #     try:

    #         parsed: Any = json.loads(payload)

    #     except json.JSONDecodeError as exc:

    #         logger.error(
    #             "Invalid JSON returned by LLM",
    #             payload=payload,
    #         )

    #         raise RuntimeError(
    #             "Invalid JSON returned by LLM."
    #         ) from exc

    #     return LLMResponse.model_validate(parsed)