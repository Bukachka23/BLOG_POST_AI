from flask import Flask, jsonify, request
from openai import OpenAI

from src.adapters.content_writer import OpenAIContentWriter
from src.core.config import Settings
from src.core.factory import create_storage_backend
from src.core.generator import BlogPostGenerator


def create_api_app(settings: Settings) -> Flask:
    """Create Flask API application."""
    app = Flask(__name__)

    # Initialize components
    content_writer = OpenAIContentWriter(settings.OPENAI_API_KEY, client=OpenAI())
    storage = create_storage_backend(settings)
    generator = BlogPostGenerator(content_writer, storage)

    @app.route("/generate-blog-post", methods=["POST"])
    def generate_blog_post():
        """API endpoint to generate blog post."""
        try:
            data = request.get_json()

            if not data or "topic" not in data:
                return jsonify({"error": "Topic is required"}), 400

            topic = data["topic"]
            tone = data.get("tone", "professional")

            result = generator.generate_and_save_blog_post(topic, tone)

            if result["status"] == "success":
                return jsonify(result), 200
            return jsonify(result), 500

        except Exception as e:
            return jsonify({"error": str(e)}), 500

    @app.route("/health", methods=["GET"])
    def health_check():
        """Health check endpoint."""
        return jsonify({"status": "healthy"}), 200

    return app
