import os
from dotenv import load_dotenv

def config():
    config_settings = {}
    """Load configuration from environment variables."""
    load_dotenv()
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    if not OPENAI_API_KEY:
        raise ValueError("Please set OPENAI_API_KEY in your .env file")
    else:
        config_settings['OPENAI_API_KEY'] = OPENAI_API_KEY
        print(f"Configuration loaded successfully")
    return config_settings

if __name__ == "__main__":
    config()