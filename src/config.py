import os
from dotenv import load_dotenv

load_dotenv()

# ============================================================================
# Azure OpenAI Configuration
# ============================================================================
AOAI_ENDPOINT = os.getenv('AOAI_ENDPOINT', 'https://sharkbanana.cognitiveservices.azure.com/')
AOAI_API_KEY = os.getenv('AOAI_API_KEY')
AOAI_DEPLOYMENT = os.getenv('AOAI_DEPLOYMENT', 'gpt4o-mini-deployment')
AOAI_API_VERSION = os.getenv('AOAI_API_VERSION', '2024-10-21')

# ============================================================================
# Azure AI Search Configuration
# ============================================================================
SEARCH_ENDPOINT = os.getenv('SEARCH_ENDPOINT')
SEARCH_API_KEY = os.getenv('SEARCH_API_KEY')
SEARCH_INDEX = os.getenv('SEARCH_INDEX', 'techconnect-index')

# ============================================================================
# Scraper Configuration
# ============================================================================
SCRAPER_TIMEOUT = int(os.getenv('SCRAPER_TIMEOUT', 30000))
SCRAPER_MAX_PAGES = int(os.getenv('SCRAPER_MAX_PAGES', 100))

# Microsoft Solution Accelerators & Architecture Samples - covering multiple domains
TARGET_URLS = [
    # Azure AI & Search Services (foundational)
    "https://learn.microsoft.com/en-us/azure/ai-services/what-are-ai-services",
    "https://learn.microsoft.com/en-us/azure/cognitive-services/openai/overview",
    "https://learn.microsoft.com/en-us/azure/search/search-what-is-azure-search",
    
    # Azure Architecture Center - Cloud Architecture Patterns
    "https://learn.microsoft.com/en-us/azure/architecture/",
    
    # Azure AI Architecture & Best Practices
    "https://learn.microsoft.com/en-us/azure/architecture/ai-ml/",
    
    # Azure Data Architecture
    "https://learn.microsoft.com/en-us/azure/architecture/data-guide/",
]

# ============================================================================
# Validation
# ============================================================================
def validate_config():
    """Validate all required configuration is present"""
    errors = []
    
    if not AOAI_API_KEY:
        errors.append("❌ AOAI_API_KEY not set in .env")
    if not SEARCH_ENDPOINT:
        errors.append("❌ SEARCH_ENDPOINT not set in .env")
    if not SEARCH_API_KEY:
        errors.append("❌ SEARCH_API_KEY not set in .env")
    
    if errors:
        print("\n".join(errors))
        raise ValueError("Missing required configuration. See .env.example")
    
    return True

if __name__ == "__main__":
    validate_config()
    print("✅ Configuration is valid!")
    print(f"   AOAI: {AOAI_ENDPOINT}")
    print(f"   Search: {SEARCH_ENDPOINT}")
    print(f"   Index: {SEARCH_INDEX}")
