"""
LLM orchestration and workflow management.

This module handles interactions with language models, managing
conversations, and orchestrating complex workflows.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class Message:
    """Represents a message in a conversation."""
    role: str  # "user", "assistant", "system"
    content: str
    metadata: Dict[str, Any] = None


@dataclass
class LLMResponse:
    """Response from an LLM."""
    content: str
    tokens_used: int = 0
    model: str = ""
    metadata: Dict[str, Any] = None


class LLMProvider(ABC):
    """Abstract base class for LLM providers."""

    @abstractmethod
    def generate(self, prompt: str, **kwargs) -> LLMResponse:
        """
        Generate response from prompt.

        Args:
            prompt: Input prompt
            **kwargs: Provider-specific parameters

        Returns:
            LLMResponse
        """
        pass

    @abstractmethod
    def chat(self, messages: List[Message], **kwargs) -> LLMResponse:
        """
        Generate response from chat messages.

        Args:
            messages: List of messages
            **kwargs: Provider-specific parameters

        Returns:
            LLMResponse
        """
        pass


class MockLLMProvider(LLMProvider):
    """Mock LLM provider for testing."""

    def generate(self, prompt: str, **kwargs) -> LLMResponse:
        """Generate mock response."""
        logger.info("MockLLMProvider: Generating response")
        return LLMResponse(
            content="This is a mock response",
            tokens_used=10,
            model="mock-model",
            metadata={"provider": "mock"}
        )

    def chat(self, messages: List[Message], **kwargs) -> LLMResponse:
        """Generate mock chat response."""
        logger.info(f"MockLLMProvider: Chat with {len(messages)} messages")
        return LLMResponse(
            content="This is a mock chat response",
            tokens_used=15,
            model="mock-model",
            metadata={"provider": "mock"}
        )


class Conversation:
    """Manages a conversation with an LLM."""

    def __init__(self, provider: LLMProvider, system_prompt: str = ""):
        """
        Initialize conversation.

        Args:
            provider: LLM provider
            system_prompt: System message for the conversation
        """
        self.provider = provider
        self.messages: List[Message] = []
        if system_prompt:
            self.messages.append(Message("system", system_prompt))

    def add_user_message(self, content: str) -> None:
        """Add user message."""
        self.messages.append(Message("user", content))

    def add_assistant_message(self, content: str) -> None:
        """Add assistant message."""
        self.messages.append(Message("assistant", content))

    def get_response(self, **kwargs) -> LLMResponse:
        """Get response from LLM."""
        logger.info(f"Getting LLM response for conversation with {len(self.messages)} messages")
        response = self.provider.chat(self.messages, **kwargs)
        self.add_assistant_message(response.content)
        return response

    def get_history(self) -> List[Dict[str, str]]:
        """Get conversation history."""
        return [
            {"role": msg.role, "content": msg.content}
            for msg in self.messages
        ]

    def clear(self) -> None:
        """Clear conversation history."""
        self.messages.clear()


class Orchestrator:
    """Orchestrates complex LLM workflows."""

    def __init__(self, provider: LLMProvider):
        """
        Initialize orchestrator.

        Args:
            provider: LLM provider
        """
        self.provider = provider
        self.conversations: Dict[str, Conversation] = {}

    def create_conversation(self, name: str, system_prompt: str = "") -> Conversation:
        """
        Create a new conversation.

        Args:
            name: Conversation name
            system_prompt: System prompt for conversation

        Returns:
            Conversation
        """
        logger.info(f"Creating conversation: {name}")
        conv = Conversation(self.provider, system_prompt)
        self.conversations[name] = conv
        return conv

    def get_conversation(self, name: str) -> Optional[Conversation]:
        """Get conversation by name."""
        return self.conversations.get(name)

    def execute_pipeline(self, steps: List[Dict[str, Any]]) -> List[LLMResponse]:
        """
        Execute a pipeline of LLM operations.

        Args:
            steps: List of operation steps

        Returns:
            List of responses
        """
        logger.info(f"Executing pipeline with {len(steps)} steps")
        responses = []

        for i, step in enumerate(steps, 1):
            logger.info(f"Executing step {i}/{len(steps)}")

            operation = step.get("operation")
            params = step.get("params", {})

            if operation == "generate":
                response = self.provider.generate(**params)
            elif operation == "chat":
                messages = [Message(**msg) for msg in params.get("messages", [])]
                response = self.provider.chat(messages, **params)
            else:
                raise ValueError(f"Unknown operation: {operation}")

            responses.append(response)

        logger.info("Pipeline execution complete")
        return responses

    def chain_operations(self, operations: List[str]) -> str:
        """
        Chain multiple operations together.

        Args:
            operations: List of operation prompts

        Returns:
            Final result
        """
        logger.info(f"Chaining {len(operations)} operations")
        result = ""

        for operation in operations:
            response = self.provider.generate(operation)
            result = response.content

        return result


# Global LLM orchestrator instance
_orchestrator: Optional[Orchestrator] = None


def initialize_orchestrator(provider: LLMProvider) -> Orchestrator:
    """
    Initialize global orchestrator.

    Args:
        provider: LLM provider

    Returns:
        Orchestrator instance
    """
    global _orchestrator
    _orchestrator = Orchestrator(provider)
    return _orchestrator


def get_orchestrator() -> Orchestrator:
    """Get global orchestrator instance."""
    global _orchestrator
    if _orchestrator is None:
        logger.warning("Orchestrator not initialized, using mock provider")
        _orchestrator = Orchestrator(MockLLMProvider())
    return _orchestrator
