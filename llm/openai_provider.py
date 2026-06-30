from __future__ import annotations

from collections.abc import Iterator
from typing import Any

from openai import OpenAI
from openai.types.chat import ChatCompletion, ChatCompletionChunk
from pydantic import PrivateAttr

from llm.llm_provider import (
    BaseLLMProvider,
    ChatMessage,
    ModelRequest,
    ModelResponse,
)


class OpenAIProvider(BaseLLMProvider):
    """OpenAI-backed LLM provider."""

    organization: str | None = None

    _client: OpenAI = PrivateAttr()

    def model_post_init(self, __context: Any) -> None:
        client_kwargs: dict[str, Any] = {
            "timeout": self.timeout,
            "max_retries": 0,
        }

        if self.api_key is not None:
            client_kwargs["api_key"] = self.api_key.get_secret_value()
        if self.base_url is not None:
            client_kwargs["base_url"] = self.base_url
        if self.organization is not None:
            client_kwargs["organization"] = self.organization

        self._client = OpenAI(**client_kwargs)

    def complete_text(self, request: ModelRequest, **kwargs: Any) -> ModelResponse:
        options = self._resolve_request_options(request)

        def _call() -> ChatCompletion:
            return self._client.chat.completions.create(
                model=self.model,
                messages=self._to_openai_messages(request.messages),
                temperature=options["temperature"],
                max_tokens=options["max_tokens"],
                stop=options["stop"],
                stream=False,
                **kwargs,
            )

        completion = self._execute_with_retries(_call)
        choice = completion.choices[0]

        return ModelResponse(
            content=choice.message.content or "",
            model=completion.model,
            finish_reason=choice.finish_reason,
        )

    @staticmethod
    def _to_openai_messages(messages: list[ChatMessage]) -> list[dict[str, str]]:
        payload: list[dict[str, str]] = []

        for message in messages:
            item: dict[str, str] = {
                "role": str(message.role),
                "content": message.content,
            }
            if message.name is not None:
                item["name"] = message.name
            payload.append(item)

        return payload
