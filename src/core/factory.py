from src.adapters.storage.airtable import AirtableStorage
from src.adapters.storage.google_sheets import GoogleSheetsStorage
from src.adapters.storage.notion import NotionStorage
from src.core.config import Settings
from src.domain.interfaces import DataStorage


def create_storage_backend(settings: Settings) -> DataStorage:
    """Factory function to create appropriate storage backend."""
    if settings.STORAGE_TYPE == "sheets":
        if not settings.GOOGLE_CREDENTIALS_PATH or not settings.GOOGLE_SPREADSHEET_KEY:
            raise ValueError("Google Sheets configuration missing")
        return GoogleSheetsStorage(settings.GOOGLE_CREDENTIALS_PATH, settings.GOOGLE_SPREADSHEET_KEY)

    if settings.STORAGE_TYPE == "airtable":
        if not settings.AIRTABLE_API_KEY or not settings.AIRTABLE_BASE_ID:
            raise ValueError("Airtable configuration missing")
        return AirtableStorage(settings.AIRTABLE_API_KEY, settings.AIRTABLE_BASE_ID)

    if settings.STORAGE_TYPE == "notion":
        if not settings.NOTION_API_KEY or not settings.NOTION_DATABASE_ID:
            raise ValueError("Notion configuration missing")
        return NotionStorage(settings.NOTION_API_KEY, settings.NOTION_DATABASE_ID)
