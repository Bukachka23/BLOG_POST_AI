import json

import openai
from openai import OpenAI

from src.domain.models import BlogPost, FAQItem, SEOData


class OpenAIContentWriter:
    """OpenAI-based content generation implementation."""

    def __init__(self, api_key: str, client: OpenAI):
        """Initialize OpenAI client."""
        openai.api_key = api_key
        self.model = "gpt-4o-mini"
        self.client = client

    def generate_content(self, topic: str, tone: str = "professional") -> BlogPost:
        """Generate comprehensive blog post content using OpenAI."""
        content_prompt = self._build_content_prompt(topic, tone)
        main_content = self._call_openai(content_prompt)

        seo_prompt = self._build_seo_prompt(topic, main_content)
        seo_data = self._call_openai(seo_prompt)

        faq_prompt = self._build_faq_prompt(topic, main_content)
        faq_data = self._call_openai(faq_prompt)

        return self._parse_response_to_blog_post(main_content, seo_data, faq_data)

    def _build_content_prompt(self, topic: str, tone: str) -> str:
        """Build prompt for main content generation."""
        return f"""
        Write a comprehensive blog post about: {topic}

        Requirements:
        - Tone: {tone}
        - Include a compelling title
        - Write an engaging description/summary (2-3 sentences)
        - Create detailed content with proper sections and headers
        - Generate a URL-friendly slug
        - Include a table of contents in markdown format
        - Content should be informative and well-structured
        - Use markdown formatting for headers and links

        Format your response as JSON with these fields:
        - title: string
        - description: string  
        - content: string (with markdown formatting)
        - slug: string (URL-friendly)
        - tableOfContents: string (markdown list)

        Respond only with valid JSON.
        """

    def _build_seo_prompt(self, topic: str, content: str) -> str:
        """Build prompt for SEO metadata generation."""
        return f"""
        Based on this blog post about {topic}, generate SEO metadata:

        Content preview: {content[:500]}...

        Create:
        - SEO title (60 characters max, compelling)
        - Meta description (155 characters max, includes keywords)

        Format as JSON:
        {{
            "title": "SEO optimized title",
            "description": "Meta description with keywords"
        }}

        Respond only with valid JSON.
        """

    def _build_faq_prompt(self, topic: str, content: str) -> str:
        """Build prompt for FAQ generation."""
        return f"""
        Based on this blog post about {topic}, generate 3-5 frequently asked questions:

        Content preview: {content[:500]}...

        Create relevant FAQs with clear, informative answers.

        Format as JSON:
        [
            {{
                "title": "Question text?",
                "description": "Detailed answer..."
            }}
        ]

        Respond only with valid JSON array.
        """

    def _call_openai(self, prompt: str) -> str:
        """Make API call to OpenAI using the Responses API."""
        try:
            response = self.client.responses.create(
                model=self.model,
                input=[
                    {
                        "role": "system",
                        "content": [
                            {
                                "type": "input_text",
                                "text": "You are a professional content writer who responds only with valid JSON."
                            }
                        ]
                    },
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "input_text",
                                "text": prompt
                            }
                        ]
                    }
                ],
                max_output_tokens=2000,
                temperature=0.7,
            )

            return response.output_text.strip()

        except Exception as e:
            raise Exception(f"OpenAI API error: {e!s}")

    def _parse_response_to_blog_post(self, main_content: str, seo_data: str, faq_data: str) -> BlogPost:
        """Parse AI responses into BlogPost object."""
        try:
            def clean_json_string(s: str) -> str:
                """Removes Markdown fences from a JSON string."""
                s = s.strip()
                if s.startswith("```json"):
                    s = s[7:]
                elif s.startswith("```"):
                    s = s[3:]

                if s.endswith("```"):
                    s = s[:-3]
                return s.strip()

            main_content_cleaned = clean_json_string(main_content)
            seo_data_cleaned = clean_json_string(seo_data)
            faq_data_cleaned = clean_json_string(faq_data)

            content_json = json.loads(main_content_cleaned)
            seo_json = json.loads(seo_data_cleaned)
            faq_json = json.loads(faq_data_cleaned)

            seo = SEOData(
                title=seo_json["title"],
                description=seo_json["description"]
            )

            faq_items = [FAQItem(title=item["title"], description=item["description"])
                         for item in faq_json]

            return BlogPost(
                title=content_json["title"],
                description=content_json["description"],
                content=content_json["content"],
                slug=content_json["slug"],
                table_of_contents=content_json["tableOfContents"],
                seo=seo,
                faq=faq_items
            )

        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse AI response: {e!s}. Raw main content was: '{main_content}'")
