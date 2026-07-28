"""
Prompt builder.

Constructs the user prompt supplied to the LLM from the
customer question and retrieved documentation.
"""

from __future__ import annotations

from app.schemas.document_rag import DocumentChunk


def build_prompt(
    question: str,
    chunks: list[DocumentChunk],
) -> str:
    """
    Build the prompt sent to the language model.
    """

    context_blocks: list[str] = []

    for chunk in chunks:

        context_blocks.append(
            f"""
====================================================
SOURCE
{chunk.metadata.source}

SECTION
{chunk.metadata.section}

CONTENT
{chunk.text}
""".strip()
        )

    context = "\n\n".join(context_blocks)

    return f"""
You MUST answer ONLY using the retrieved documentation.

If the answer cannot be found in the documentation, reply exactly:

"The requested information cannot be determined from our current documentation."

DO NOT use outside knowledge.

DO NOT invent information.

DO NOT return API request examples unless the customer explicitly asked for one.

====================================================
CUSTOMER QUESTION

{question}

====================================================
RETRIEVED DOCUMENTATION

{context}

====================================================

Your response MUST be valid JSON.

Return EXACTLY this schema.

{{
    "answer": "<answer for the customer>",

    "citations": [
        "<source#section>"
    ],

    "confidence": "High",

    "escalate": false,

    "reason": null
}}

Rules:

1. Return ONLY JSON.
2. Do NOT use markdown.
3. Do NOT wrap JSON inside ``` blocks.
4. Every factual statement must be supported by at least one citation.
5. citations must contain every source used.
6. confidence must be one of:
   - High
   - Medium
   - Low
7. escalate must be true or false.
8. reason should be null unless you could not fully answer.

Your entire response must be ONLY the JSON object.
""".strip()