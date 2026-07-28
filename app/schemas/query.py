# """Query schemas."""

# from typing import Literal

# from pydantic import BaseModel, Field


# class QueryRequest(BaseModel):
#     """Customer support query payload."""

#     query: str = Field(..., min_length=1)


# class QueryResponse(BaseModel):
#     """RAG answer response."""

#     answer: str
#     citations: list[str]
#     confidence: Literal["High", "Medium", "Low"]
#     escalate: bool
#     guardrail_flags: list[str]


# class HealthResponse(BaseModel):
#     """Health endpoint response."""

#     status: str
