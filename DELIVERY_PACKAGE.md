# TechConnect6 - Complete Package

This folder contains everything Skillable needs to build a self-serve RAG (Retrieval-Augmented Generation) solution.

---

## 📦 What's Inside

### Core Application
- **src/scraper.py** - Async web scraper for documentation
- **src/azure_search_indexer.py** - Index creation and document upload
- **src/assistants_rag.py** - Interactive RAG assistant
- **src/config.py** - Configuration management

### Setup & Configuration
- **SETUP.ps1** - Automated Azure resource creation (run once)
- **.env.example** - Configuration template
- **requirements.txt** - Python dependencies

### Documentation
- **README.md** - Full project overview
- **QUICK_START.md** - 5-step quick start guide
- **docs/SETUP_GUIDE.md** - Detailed step-by-step setup
- **docs/CUSTOMIZATION.md** - How to customize the solution
- **docs/TROUBLESHOOTING.md** - Common issues and solutions

---

## 🚀 Get Started in 20 Minutes

### Step 1: Run Setup
```powershell
.\SETUP.ps1
```
Creates Azure resources and configures environment (5 min).

### Step 2: Update Documentation URLs
```powershell
notepad .env
# Update TARGET_URLS with your documentation
```

### Step 3: Scrape Documentation
```powershell
python src/scraper.py
```
Extracts content from your URLs (5-10 min).

### Step 4: Index Documents
```powershell
python src/azure_search_indexer.py
```
Makes content searchable (2 min).

### Step 5: Test the RAG Assistant
```powershell
python src/assistants_rag.py

Q: What is this about?
Q: exit
```
Test with live questions (5 min).

---

## 📚 Architecture

```
Documentation URLs
    ↓
[Scraper] → Extract text using Playwright + BeautifulSoup
    ↓
JSON Files (in scraped_data/)
    ↓
[Indexer] → Upload to Azure AI Search
    ↓
Searchable Index
    ↓
[RAG Assistant] → Answer questions with citations
    ↓
Grounded Answers + Source Citations
```

---

## 🔑 Key Features

✅ **Full-Text Search** - Find relevant documentation instantly  
✅ **RAG Pattern** - Ground LLM answers in your actual documentation  
✅ **Source Citations** - Every answer includes where the info came from  
✅ **Multi-Turn Conversations** - Thread-based assistant keeps context  
✅ **Automated Setup** - One PowerShell script creates all Azure resources  
✅ **Zero Dependencies** - All Python packages included in requirements.txt  
✅ **Error Handling** - Graceful degradation when services are unavailable  
✅ **Customizable** - Change prompts, models, search parameters easily  

---

## 📋 System Requirements

- **Azure Subscription** (with Azure OpenAI access)
- **Python 3.10+**
- **PowerShell 5.1+**
- **Azure CLI** (installed and authenticated)
- **Public Documentation URLs** (for web scraping)

---

## 🎯 Use Cases

- **Documentation AI** - Answer questions about your product docs
- **Knowledge Base** - Build a searchable AI for internal wikis
- **Learning Assistant** - Skillable integration for guided learning
- **Support AI** - Answer customer questions with official sources
- **Onboarding** - Automated documentation guide for new users

---

## 📊 Configuration

All configuration is environment-based (`.env` file):

```env
# Azure OpenAI (LLM endpoint)
AOAI_ENDPOINT=https://xxx.openai.azure.com/
AOAI_API_KEY=xxx
AOAI_DEPLOYMENT=xxx
AOAI_API_VERSION=2024-10-21

# Azure AI Search (knowledge base)
SEARCH_ENDPOINT=https://xxx.search.windows.net
SEARCH_API_KEY=xxx
SEARCH_INDEX=techconnect-index

# What to scrape
TARGET_URLS=url1,url2,url3
```

---

## 🔧 Customization Examples

### Change System Prompt
Edit `src/assistants_rag.py` line ~60:
```python
system_instructions = "Your custom instructions..."
```

### Change Search Results Count
Edit `src/assistants_rag.py` line ~130:
```python
docs = self.search_knowledge_base(question, top_k=5)
```

### Use Different Model
Edit `.env`:
```env
AOAI_DEPLOYMENT=gpt-4-turbo
```

### Add More Documentation
Edit `.env`:
```env
TARGET_URLS=url1,url2,url3,url4,url5
```

See `docs/CUSTOMIZATION.md` for advanced customization.

---

## 🐛 Troubleshooting

### Scraper hangs
→ Check URL is accessible, increase `SCRAPER_TIMEOUT` in `.env`

### No documents indexed
→ Re-run scraper: `python src/scraper.py`

### Assistant returns empty answers
→ Verify Azure OpenAI credentials and deployment name

### Search returns no results
→ Check documents were uploaded to index in Azure Portal

See `docs/TROUBLESHOOTING.md` for detailed solutions.

---

## 📖 Documentation Map

| Document | Purpose |
|----------|---------|
| **README.md** | Project overview, features, architecture |
| **QUICK_START.md** | 5-step quick start card |
| **docs/SETUP_GUIDE.md** | Detailed phase-by-phase setup |
| **docs/CUSTOMIZATION.md** | Adapting the solution |
| **docs/TROUBLESHOOTING.md** | Common issues & solutions |
| **SETUP.ps1** | Automated Azure setup script |

---

## 🚀 Next Steps for Skillable

1. **Provide this folder to learners**
2. **Learners run:**
   ```powershell
   .\SETUP.ps1
   ```
3. **Learners update `.env`** with their documentation URLs
4. **Learners run the pipeline:**
   - `python src/scraper.py`
   - `python src/azure_search_indexer.py`
   - `python src/assistants_rag.py`
5. **Learners test and customize** as needed

---

## 📦 Python Packages

All dependencies in `requirements.txt`:

- **playwright** - Web browser automation
- **beautifulsoup4** - HTML parsing
- **azure-search-documents** - Azure AI Search client
- **azure-identity** - Azure authentication
- **python-dotenv** - Environment variable management
- **openai** - Azure OpenAI client

Install with: `pip install -r requirements.txt`

---

## 🔐 Security

- ✅ API keys in `.env` (not in code)
- ✅ `.env` in `.gitignore` (never committed)
- ✅ Environment-based configuration
- ✅ Azure managed identities ready (for production)

---

## 📞 Support Resources

- See `docs/SETUP_GUIDE.md` for detailed setup help
- See `docs/TROUBLESHOOTING.md` for common issues
- See `docs/CUSTOMIZATION.md` for advanced usage
- Review `README.md` for full project details

---

## ✅ Quality Checklist

- ✅ Works with Azure Free Tier (but slower)
- ✅ Handles JavaScript-heavy websites
- ✅ Respects rate limiting (S0/S1 tiers)
- ✅ Gracefully handles errors
- ✅ Fully documented with guides
- ✅ Customizable for different use cases
- ✅ Ready for Skillable integration

---

## 🎉 Ready to Build!

You have everything needed to:
1. Scrape your documentation
2. Index it in Azure Search
3. Build a grounded AI assistant
4. Test with live questions
5. Customize for your use case

**Start with `QUICK_START.md` or run `.\SETUP.ps1`!**

---

**Version**: 1.0  
**Last Updated**: January 2026  
**For Skillable**: Self-serve, fully automated RAG solution
