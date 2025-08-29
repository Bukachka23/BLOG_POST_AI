import requests

from src.domain.interfaces import DataStorage
from src.domain.models import BlogPost


class NotionStorage(DataStorage):
    """Notion storage implementation."""

    def __init__(self, api_key: str, database_id: str):
        """Initialize Notion client."""
        self.api_key = api_key
        self.database_id = database_id
        self.base_url = "https://api.notion.com/v1"

    def save_blog_post(self, blog_post: BlogPost) -> bool:
        """Save blog post to Notion database."""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
                "Notion-Version": "2022-06-28"
            }

            # Prepare data for Notion
            data = {
                "parent": {"database_id": self.database_id},
                "properties": {
                    "Title": {"title": [{"text": {"content": blog_post.title}}]},
                    "Description": {"rich_text": [{"text": {"content": blog_post.description}}]},
                    "Slug": {"rich_text": [{"text": {"content": blog_post.slug}}]},
                    "SEO Title": {"rich_text": [{"text": {"content": blog_post.seo.title}}]},
                    "SEO Description": {"rich_text": [{"text": {"content": blog_post.seo.description}}]}
                }
            }

            url = f"{self.base_url}/pages"
            response = requests.post(url, headers=headers, json=data)
            response.raise_for_status()
            return True

        except requests.RequestException as e:
            print(f"Error saving to Notion: {e!s}")
            return False
