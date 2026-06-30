from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterator
from enum import StrEnum
from time import sleep
from typing import Any, Callable, TypeVar

from pydantic import BaseModel, ConfigDict, Field, SecretStr, field_validator

T = TypeVar("T")


class ChatRole(StrEnum):
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"
    TOOL = "tool"


class ChatMessage(BaseModel):
    role: ChatRole | str
    content: str
    name: str | None = None


class TokenUsage(BaseModel):
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0


class ModelRequest(BaseModel):
    messages: list[ChatMessage]
    temperature: float | None = None
    max_tokens: int | None = None
    stop: list[str] | None = None

    @field_validator("messages")
    @classmethod
    def messages_must_not_be_empty(cls, messages: list[ChatMessage]) -> list[ChatMessage]:
        if not messages:
            raise ValueError("messages must contain at least one message")
        return messages


class ModelResponse(BaseModel):
    content: str
    model: str
    finish_reason: str | None = None
    usage: TokenUsage | None = None


class BaseLLMProvider(BaseModel, ABC):
    """Base class for LLM providers.

    Handles shared concerns such as configuration validation, retries,
    token counting, and typed request/response models.
    """

    model_config = ConfigDict(validate_assignment=True, extra="forbid")

    model: str
    api_key: SecretStr | None = None
    base_url: str | None = None
    timeout: float = Field(default=60.0, gt=0)
    max_retries: int = Field(default=3, ge=0)
    retry_delay: float = Field(default=1.0, ge=0)
    default_temperature: float = Field(default=0.7, ge=0, le=2)
    default_max_tokens: int | None = Field(default=None, gt=0)

    def complete_text(self, prompt: str, **kwargs: Any) -> str:
        """Convenience wrapper for single-turn text completion."""
        request = ModelRequest(
            messages=[ChatMessage(role=ChatRole.USER, content=prompt)],
            temperature=kwargs.pop("temperature", None),
            max_tokens=kwargs.pop("max_tokens", None),
            stop=kwargs.pop("stop", None),
        )
        return self.complete(request, **kwargs).content

    def _resolve_request_options(self, request: ModelRequest) -> dict[str, Any]:
        return {
            "temperature": (
                request.temperature
                if request.temperature is not None
                else self.default_temperature
            ),
            "max_tokens": (
                request.max_tokens
                if request.max_tokens is not None
                else self.default_max_tokens
            ),
            "stop": request.stop,
        }
