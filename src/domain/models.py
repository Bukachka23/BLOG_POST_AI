from dataclasses import dataclass


@dataclass
class SEOData:
    """SEO metadata for blog posts."""

    title: str
    description: str


@dataclass
class FAQItem:
    """FAQ item with title and description."""

    title: str
    description: str


@dataclass
class BlogPost:
    """Complete blog post data structure."""

    title: str
    description: str
    content: str
    slug: str
    table_of_contents: str
    seo: SEOData
    faq: list[FAQItem]
