from src.api.routes import create_api_app
from src.core.config import get_settings

settings = get_settings()
app = create_api_app(settings)

if __name__ == "__main__":
    # Create and run the Flask application
    app.run(debug=True, host="0.0.0.0", port=8765)
