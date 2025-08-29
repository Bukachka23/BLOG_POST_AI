from functools import lru_cache
from typing import Literal

from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

# Load environment variables from a .env file
load_dotenv(override=True)


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # General Settings
    STORAGE_TYPE: Literal["sheets", "airtable", "notion"] = Field(
        default="sheets",
        description="The storage backend to use ('sheets', 'airtable', or 'notion')."
    )

    # OpenAI Settings
    OPENAI_API_KEY: str = Field(..., description="Your OpenAI API Key.")

    # Google Sheets Settings (required if STORAGE_TYPE is 'sheets')
    GOOGLE_CREDENTIALS_PATH: str | None = Field(None, description="Path to Google service account credentials JSON.")
    GOOGLE_SPREADSHEET_KEY: str | None = Field(None, description="The key of the Google Sheet to save posts to.")

    # Airtable Settings (required if STORAGE_TYPE is 'airtable')
    AIRTABLE_API_KEY: str | None = Field(None, description="Your Airtable API Key.")
    AIRTABLE_BASE_ID: str | None = Field(None, description="The ID of your Airtable Base.")

    # Notion Settings (required if STORAGE_TYPE is 'notion')
    NOTION_API_KEY: str | None = Field(None, description="Your Notion API Key.")
    NOTION_DATABASE_ID: str | None = Field(None, description="The ID of your Notion Database.")

    # Pydantic settings configuration
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    """Returns a cached instance of the Settings object."""
    return Settings()
