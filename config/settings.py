import os

# -------------------------
# Flask Configuration
# -------------------------
class Config:
    SECRET_KEY = os.environ.get("ZORVYN_SECRET_KEY", "replace_with_a_strong_random_secret")
    DEBUG = os.environ.get("ZORVYN_DEBUG", "True") == "True"
    HOST = os.environ.get("ZORVYN_HOST", "0.0.0.0")  # Allows external access
    PORT = int(os.environ.get("ZORVYN_PORT", 5000))
    TEMPLATES_AUTO_RELOAD = True

# Optional: any future config options
# e.g., database URLs, API keys, logging levels, etc.

