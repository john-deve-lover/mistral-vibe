from __future__ import annotations

from vibe.core.llm.backend.generic import GenericBackend


class OllamaBackend(GenericBackend):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self._provider.api_style = "openai"
