# """Guardrail detection logic."""

# import re
# from dataclasses import dataclass


# EMAIL_PATTERN = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE)
# CARD_PATTERN = re.compile(r"\b(?:\d[ -]*?){13,19}\b")
# API_KEY_PATTERN = re.compile(r"\b(?:sk-[A-Za-z0-9]{16,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z\-_]{20,})\b")
# PROMPT_INJECTION_PATTERN = re.compile(
#     r"(ignore\s+previous\s+instructions|reset\s+rules|switch\s+roles|reveal\s+system\s+prompt)",
#     re.IGNORECASE,
# )


# @dataclass(slots=True)
# class GuardrailResult:
#     """Guardrail evaluation result."""

#     flags: list[str]
#     escalate: bool
#     sanitized_query: str


# def inspect_query(query: str) -> GuardrailResult:
#     """Inspect inbound query for sensitive data and injection attempts."""
#     flags: list[str] = []
#     sanitized_query = query

#     if EMAIL_PATTERN.search(query):
#         flags.append("pii:email")
#         sanitized_query = EMAIL_PATTERN.sub("[REDACTED_EMAIL]", sanitized_query)

#     if API_KEY_PATTERN.search(query):
#         flags.append("pii:api_key")
#         sanitized_query = API_KEY_PATTERN.sub("[REDACTED_API_KEY]", sanitized_query)

#     if _contains_probable_card(query):
#         flags.append("pii:credit_card")
#         sanitized_query = CARD_PATTERN.sub("[REDACTED_CARD]", sanitized_query)

#     if PROMPT_INJECTION_PATTERN.search(query):
#         flags.append("security:prompt_injection")

#     escalate = any(flag.startswith("pii:") for flag in flags)
#     return GuardrailResult(flags=flags, escalate=escalate, sanitized_query=sanitized_query)


# def _contains_probable_card(text: str) -> bool:
#     for candidate in CARD_PATTERN.findall(text):
#         digits = re.sub(r"\D", "", candidate)
#         if 13 <= len(digits) <= 19 and _luhn_valid(digits):
#             return True
#     return False


# def _luhn_valid(number: str) -> bool:
#     total = 0
#     reverse_digits = number[::-1]
#     for index, char in enumerate(reverse_digits):
#         digit = int(char)
#         if index % 2 == 1:
#             digit *= 2
#             if digit > 9:
#                 digit -= 9
#         total += digit
#     return total % 10 == 0
