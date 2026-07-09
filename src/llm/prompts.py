"""
LLM prompt templates and management.

This module provides prompt templates for various tasks and utilities
for prompt construction and management.
"""

from typing import Dict, Any, Optional
from enum import Enum
import logging

logger = logging.getLogger(__name__)


class PromptType(Enum):
    """Types of prompts available."""
    ANALYSIS = "analysis"
    CLASSIFICATION = "classification"
    GENERATION = "generation"
    SUMMARIZATION = "summarization"
    QUESTION_ANSWERING = "qa"
    REASONING = "reasoning"


class PromptTemplate:
    """Template for constructing prompts."""

    def __init__(self, name: str, template: str, variables: list):
        """
        Initialize prompt template.

        Args:
            name: Template name
            template: Template string with {variable} placeholders
            variables: List of variable names
        """
        self.name = name
        self.template = template
        self.variables = variables

    def render(self, **kwargs) -> str:
        """
        Render prompt with provided variables.

        Args:
            **kwargs: Variable values

        Returns:
            Rendered prompt
        """
        missing = set(self.variables) - set(kwargs.keys())
        if missing:
            raise ValueError(f"Missing variables: {missing}")

        return self.template.format(**kwargs)

    def __repr__(self) -> str:
        return f"PromptTemplate({self.name})"


class PromptLibrary:
    """Library of prompt templates."""

    def __init__(self):
        """Initialize prompt library."""
        self.templates: Dict[str, PromptTemplate] = {}
        self._load_default_templates()

    def _load_default_templates(self) -> None:
        """Load default prompt templates."""

        # Analysis prompt
        self.register_template(
            PromptTemplate(
                "analysis",
                """Analyze the following content and provide insights:

Content:
{content}

Please provide:
1. Key themes and patterns
2. Important details
3. Potential implications

Analysis:""",
                ["content"]
            )
        )

        # Classification prompt
        self.register_template(
            PromptTemplate(
                "classification",
                """Classify the following text into one of these categories: {categories}

Text:
{text}

Classification:""",
                ["text", "categories"]
            )
        )

        # Summarization prompt
        self.register_template(
            PromptTemplate(
                "summarization",
                """Summarize the following text in {length} sentences:

Text:
{text}

Summary:""",
                ["text", "length"]
            )
        )

        # Question answering prompt
        self.register_template(
            PromptTemplate(
                "qa",
                """Context:
{context}

Question: {question}

Answer based on the context above:""",
                ["context", "question"]
            )
        )

        # Reasoning prompt
        self.register_template(
            PromptTemplate(
                "reasoning",
                """Think through the following problem step by step:

Problem: {problem}

Let's reason through this:""",
                ["problem"]
            )
        )

    def register_template(self, template: PromptTemplate) -> None:
        """
        Register a prompt template.

        Args:
            template: PromptTemplate to register
        """
        logger.info(f"Registering prompt template: {template.name}")
        self.templates[template.name] = template

    def get_template(self, name: str) -> Optional[PromptTemplate]:
        """
        Get a prompt template by name.

        Args:
            name: Template name

        Returns:
            PromptTemplate or None
        """
        return self.templates.get(name)

    def render_prompt(self, template_name: str, **kwargs) -> str:
        """
        Render a prompt from template.

        Args:
            template_name: Name of template
            **kwargs: Variable values

        Returns:
            Rendered prompt
        """
        template = self.get_template(template_name)
        if not template:
            raise ValueError(f"Template not found: {template_name}")

        return template.render(**kwargs)

    def list_templates(self) -> list:
        """List all available template names."""
        return list(self.templates.keys())


class PromptBuilder:
    """Builder for constructing complex prompts."""

    def __init__(self):
        """Initialize prompt builder."""
        self.parts = []

    def add_system_message(self, message: str) -> "PromptBuilder":
        """Add system message."""
        self.parts.append(f"System: {message}")
        return self

    def add_context(self, context: str) -> "PromptBuilder":
        """Add context."""
        self.parts.append(f"Context:\n{context}")
        return self

    def add_instruction(self, instruction: str) -> "PromptBuilder":
        """Add instruction."""
        self.parts.append(f"Instruction:\n{instruction}")
        return self

    def add_examples(self, examples: list) -> "PromptBuilder":
        """Add examples."""
        for i, example in enumerate(examples, 1):
            self.parts.append(f"Example {i}:\n{example}")
        return self

    def add_query(self, query: str) -> "PromptBuilder":
        """Add query."""
        self.parts.append(f"Query:\n{query}")
        return self

    def build(self) -> str:
        """Build the final prompt."""
        return "\n\n".join(self.parts)


# Global prompt library instance
_prompt_library = PromptLibrary()


def get_prompt_library() -> PromptLibrary:
    """Get global prompt library."""
    return _prompt_library
