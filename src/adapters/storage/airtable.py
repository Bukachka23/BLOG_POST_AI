import json
from dataclasses import asdict

import requests

from src.domain.interfaces import DataStorage
from src.domain.models import BlogPost


class AirtableStorage(DataStorage):
    """Airtable storage implementation."""

    def __init__(self, api_key: str, base_id: str, table_name: str = "Blog Posts"):
        """Initialize Airtable client."""
        self.api_key = api_key
        self.base_id = base_id
        self.table_name = table_name
        self.base_url = f"https://api.airtable.com/v0/{base_id}/{table_name}"

    def save_blog_post(self, blog_post: BlogPost) -> bool:
        """Save blog post to Airtable."""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }

            # Prepare data for Airtable
            data = {
                "fields": {
                    "Title": blog_post.title,
                    "Description": blog_post.description,
                    "Content": blog_post.content,
                    "Slug": blog_post.slug,
                    "Table of Contents": blog_post.table_of_contents,
                    "SEO Title": blog_post.seo.title,
                    "SEO Description": blog_post.seo.description,
                    "FAQ": json.dumps([asdict(faq) for faq in blog_post.faq])
                }
            }

            response = requests.post(self.base_url, headers=headers, json=data)
            response.raise_for_status()
            return True

        except requests.RequestException as e:
            print(f"Error saving to Airtable: {e!s}")
            return False
