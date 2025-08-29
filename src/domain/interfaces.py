from abc import ABC, abstractmethod
from typing import Protocol

from src.domain.models import BlogPost


class ContentWriter(Protocol):
    """Protocol for AI content generation services."""

    def generate_content(self, topic: str, tone: str = "professional") -> BlogPost:
        """Generate blog post content from topic."""
        ...


class DataStorage(ABC):
    """Abstract base class for data storage implementations."""

    @abstractmethod
    def save_blog_post(self, blog_post: BlogPost) -> bool:
        """Save blog post to storage backend."""
