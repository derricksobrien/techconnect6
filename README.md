# TechConnect6 - Self-Serve RAG Solution

**Build a grounded AI assistant that searches your documentation and answers questions with source citations.**

This is a **self-serve, fully automated** implementation of a Retrieval-Augmented Generation (RAG) system designed for Skillable environments.

---

## 🎯 What You'll Build

```
Your Documentation 
    ↓
Web Scraper (Playwright + BeautifulSoup)
    ↓
Azure AI Search Index (full-text search)
    ↓
Azure OpenAI Assistants API (GPT-4o or 4o-mini)
    ↓
Grounded Answers with Source Citations
```

**Result**: An AI assistant that can answer questions about your documentation while citing exactly where it found the information.

---

## 📋 Prerequisites

Before starting, ensure you have:

- ✅ **Azure Subscription** with these resources created:
  - **Azure OpenAI Service** with a deployed model (GPT-4, GPT-4 Turbo, or GPT-4o)
  - **Azure AI Search Service** (for indexing documents)
- ✅ **Local Machine**:
  - Python 3.10+
  - PowerShell 5.1+
  - Azure CLI installed and configured
- ✅ **Your Documentation**: URLs to any public web documentation

### Required Azure Resources

| Resource | Purpose | Setup |
|----------|---------|-------|
| Azure OpenAI | LLM for answering questions | Create service + deploy a model |
| Azure AI Search | Document indexing & retrieval | Create service + index documents |

**Don't have these yet?** See the [Azure Setup Guide](docs/SETUP_GUIDE.md) for step-by-step instructions.

---

## ⏱️ Timeline

| Phase | What | Time |
|-------|------|------|
| 1 | Run setup script (auto-creates Azure resources) | 5 min |
| 2 | Update documentation URLs in `.env` | 2 min |
| 3 | Scrape your documentation | 5-10 min |
| 4 | Index scraped documents | 2 min |
| 5 | Test the RAG assistant | 5 min |
| **Total** | | **~20 min** |

---

## 🚀 Quick Start (5 Steps)

### Step 1: Clone & Navigate
```powershell
cd techconnect6
```

### Step 2: Run Automated Setup
```powershell
.\SETUP.ps1
```

This script:
- ✅ Validates Azure CLI and Python
- ✅ Creates Azure AI Search service
- ✅ Prompts for Azure OpenAI details
- ✅ Creates `.env` configuration
- ✅ Sets up Python virtual environment
- ✅ Installs all dependencies

### Step 3: Update Documentation URLs
Edit `.env` and update `TARGET_URLS`:

```env
# Change this to your documentation URLs
TARGET_URLS=https://your-docs-site.com,https://wiki.yourcompany.com
```

### Step 4: Scrape Your Documentation
```powershell
python src/scraper.py
```

This creates `scraped_data/*.json` with extracted content.

### Step 5: Index & Test
```powershell
# Index the documents
python src/azure_search_indexer.py

# Test the assistant
python src/assistants_rag.py
```

---

## 📁 Project Structure

```
techconnect6/
├── src/
│   ├── __init__.py                 # Package initialization
│   ├── config.py                   # Configuration & environment variables
│   ├── scraper.py                  # Web scraper (Playwright + BeautifulSoup)
│   ├── azure_search_indexer.py     # Index creation & document upload
│   └── assistants_rag.py           # RAG assistant (interactive REPL)
├── docs/
│   ├── SETUP_GUIDE.md              # Detailed setup instructions
│   ├── TROUBLESHOOTING.md          # Common issues & solutions
│   └── CUSTOMIZATION.md            # How to customize the solution
├── scraped_data/                   # JSON files (created by scraper)
├── .env.example                    # Configuration template
├── .env                            # Your actual configuration (created by SETUP.ps1)
├── requirements.txt                # Python dependencies
├── SETUP.ps1                       # Automated Azure setup
└── README.md                       # This file
```

---

## 🔧 Configuration

The solution uses **environment variables** stored in `.env`:

```env
# Azure OpenAI (your LLM endpoint)
AOAI_ENDPOINT=https://your-aoai.openai.azure.com/
AOAI_API_KEY=your-api-key-here
AOAI_DEPLOYMENT=your-deployment-name
AOAI_API_VERSION=2024-10-21

# Azure AI Search (your knowledge base)
SEARCH_ENDPOINT=https://your-search.search.windows.net
SEARCH_API_KEY=your-admin-key-here
SEARCH_INDEX=techconnect-index

# Documentation URLs (what to scrape)
TARGET_URLS=https://docs1.com,https://docs2.com
```

**Never commit `.env` to git** — it contains secrets!

---

## 📊 How It Works

### Phase 1: Scraping
```
TARGET_URLS (from config)
    ↓
[Playwright Browser] → Loads each URL, waits for JavaScript
    ↓
[BeautifulSoup] → Extracts clean text (removes nav, footer, scripts)
    ↓
scraped_data/*.json (clean documents ready for indexing)
```

### Phase 2: Indexing
```
scraped_data/*.json
    ↓
[Azure Search Manager] → Creates index schema
    ↓
[Upload Documents] → Batch upload to Azure Search
    ↓
techconnect-index (searchable, full-text indexed)
```

### Phase 3: RAG (Retrieval-Augmented Generation)
```
User Question: "How do I configure X?"
    ↓
[Search] → Find top 3 relevant documents
    ↓
[Context Building] → Format documents with titles & URLs
    ↓
[Azure OpenAI] → Send context + question to LLM
    ↓
[Response + Citations] → "Based on Doc1, Doc2... Here's the answer"
```

---

## 🤖 Running the Assistant

Interactive mode:
```powershell
python src/assistants_rag.py
```

Then ask questions:
```
Q: How do I set up my documentation?
Q: What are best practices for RAG systems?
Q: Explain retrieval-augmented generation
Q: exit
```

The assistant will:
1. 🔍 Search your indexed documents
2. 🧠 Use Azure OpenAI to generate answers
3. 📄 Cite sources (document titles + URLs)

---

## 🛠️ Customization

### Change Search Results Count
Edit `src/assistants_rag.py`, line ~75:
```python
docs = self.search_knowledge_base(question, top_k=5)  # Change from 3 to 5
```

### Change LLM Model
Edit `src/config.py`:
```python
AOAI_DEPLOYMENT = "gpt-4-turbo"  # Change deployment name
```

### Add More Documentation URLs
Edit `.env`:
```env
TARGET_URLS=url1,url2,url3,url4,url5
```

### Customize Assistant Prompt
Edit `src/assistants_rag.py`, line ~60:
```python
system_instructions = """Your custom instructions here..."""
```

---

## ❓ Troubleshooting

### ❌ "Not logged into Azure"
```powershell
az login
```

### ❌ "AOAI_API_KEY not set"
Check your `.env` file:
```powershell
cat .env | Select-String "AOAI"
```

### ❌ Scraper hangs or fails
- URLs might be blocked or require auth
- Try simpler URLs first
- Increase timeout in `.env`: `SCRAPER_TIMEOUT=60000`

### ❌ "No documents found" in search
```powershell
# Check scraped_data folder
ls scraped_data/

# Re-run indexer
python src/azure_search_indexer.py
```

### ❌ Assistant returns empty answers
- Make sure index has documents (check Azure Portal)
- Verify AOAI deployment name is correct
- Check Search API key is valid

For more help, see `docs/TROUBLESHOOTING.md`.

---

## 📚 Key Files Explained

| File | Purpose |
|------|---------|
| `src/config.py` | Loads environment variables, validates configuration |
| `src/scraper.py` | Async web scraper using Playwright + BeautifulSoup |
| `src/azure_search_indexer.py` | Creates/manages Azure Search index |
| `src/assistants_rag.py` | Interactive RAG assistant using Assistants API |
| `SETUP.ps1` | Automated Azure resource creation |
| `.env` | Your configuration (credentials, URLs) |

---

## 🔐 Security Notes

- ✅ API keys stored in `.env` (add to `.gitignore`)
- ✅ Never commit secrets to git
- ✅ `.env` is for local development only
- ✅ Use Azure Managed Identities in production

---

## 🎓 Learning Outcomes

After completing this solution, you'll understand:

1. **RAG Pattern**: How to combine search + LLM for grounded answers
2. **Web Scraping**: Async scraping with Playwright
3. **Full-Text Search**: Indexing & searching with Azure AI Search
4. **Azure OpenAI**: Using Assistants API for multi-turn conversations
5. **Python Best Practices**: Configuration, error handling, async patterns

---

## 📞 Support

- **Detailed Setup**: See `docs/SETUP_GUIDE.md`
- **Common Issues**: See `docs/TROUBLESHOOTING.md`
- **Customization**: See `docs/CUSTOMIZATION.md`

---

## ✨ What's Included

- ✅ **Async Web Scraper** (Playwright + BeautifulSoup)
- ✅ **Azure Search Integration** (full-text + semantic search)
- ✅ **RAG Pipeline** (retrieval + LLM generation)
- ✅ **Assistants API** (thread-based, multi-turn conversations)
- ✅ **Automated Setup** (PowerShell script)
- ✅ **Configuration Management** (environment-based)
- ✅ **Source Citations** (grounded answers)
- ✅ **Error Handling** (graceful degradation)

---

## 🚀 Next Steps

1. Run `.\SETUP.ps1`
2. Update `.env` with your documentation URLs
3. Run `python src/scraper.py`
4. Run `python src/azure_search_indexer.py`
5. Run `python src/assistants_rag.py` and ask questions!

**Happy building!** 🎉
