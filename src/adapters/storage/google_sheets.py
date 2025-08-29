from pathlib import Path

import gspread
from google.oauth2.service_account import Credentials

from src.domain.interfaces import DataStorage
from src.domain.models import BlogPost


class GoogleSheetsStorage(DataStorage):
    """Google Sheets storage implementation."""

    def __init__(self, credentials_path: str, spreadsheet_key: str, worksheet_name: str = "Blog Posts"):
        self.credentials_path = Path(credentials_path)
        self.spreadsheet_key = spreadsheet_key
        self.worksheet_name = worksheet_name
        self._setup_client()

    def _setup_client(self):
        """Setup Google Sheets API client."""
        scope = [
            "https://spreadsheets.google.com/feeds",
            "https://www.googleapis.com/auth/drive"
        ]

        credentials = Credentials.from_service_account_file(self.credentials_path, scopes=scope)
        self.client = gspread.authorize(credentials)
        self.spreadsheet = self.client.open_by_key(self.spreadsheet_key)

    def save_blog_post(self, blog_post: BlogPost) -> bool:
        """Save blog post to Google Sheets."""
        try:
            worksheet = self._get_or_create_worksheet()
            faq_items = []
            for i, item in enumerate(blog_post.faq, 1):
                faq_items.append(f"Q{i}: {item.title}\nA{i}: {item.description}")

            formatted_faq = "\n\n".join(faq_items)
            row_data = [
                blog_post.title,
                blog_post.description,
                blog_post.content,
                blog_post.slug,
                blog_post.table_of_contents,
                blog_post.seo.title,
                blog_post.seo.description,
                formatted_faq
            ]

            worksheet.append_row(row_data)
            return True

        except Exception as e:
            print(f"Error saving to Google Sheets: {e!s}")
            return False

    def _get_or_create_worksheet(self):
        """Get existing worksheet or create new one."""
        try:
            return self.spreadsheet.worksheet(self.worksheet_name)
        except gspread.WorksheetNotFound:
            worksheet = self.spreadsheet.add_worksheet(
                title=self.worksheet_name,
                rows=1000,
                cols=8
            )

            headers = [
                "Title", "Description", "Content", "Slug",
                "Table of Contents", "SEO Title", "SEO Description", "FAQ"
            ]
            worksheet.append_row(headers)
            return worksheet
