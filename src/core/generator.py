from dataclasses import asdict

from src.domain.interfaces import ContentWriter, DataStorage


class BlogPostGenerator:
    """Main blog post generation orchestrator."""

    def __init__(self, content_writer: ContentWriter, storage: DataStorage):
        """Initialize with content writer and storage backend."""
        self.content_writer = content_writer
        self.storage = storage

    def generate_and_save_blog_post(self, topic: str, tone: str = "professional") -> dict:
        """Generate blog post content and save to storage."""
        try:
            blog_post = self.content_writer.generate_content(topic, tone)
            success = self.storage.save_blog_post(blog_post)

            if success:
                return {
                    "status": "success",
                    "message": "Blog post generated and saved successfully",
                    "data": asdict(blog_post)
                }
            return {
                "status": "error",
                "message": "Failed to save blog post to storage",
                "data": asdict(blog_post)
            }

        except Exception as e:
            return {
                "status": "error",
                "message": f"Failed to generate blog post: {e!s}",
                "data": None
            }
