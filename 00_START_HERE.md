# 🚀 TechConnect6 - START HERE

**Complete Self-Serve RAG Solution for Skillable**

This package contains everything needed to build a grounded AI assistant that searches documentation and answers questions with source citations.

---

## 📦 What You Have

A complete, production-ready RAG (Retrieval-Augmented Generation) solution with:

✅ **Web Scraper** - Extracts text from your documentation URLs  
✅ **Search Index** - Full-text searchable knowledge base  
✅ **AI Assistant** - Answers questions with source citations  
✅ **Automated Setup** - One PowerShell script creates all Azure resources  
✅ **Complete Documentation** - Setup guides, troubleshooting, customization  
✅ **No Dependencies** - All packages included in requirements.txt  

---

## ⏱️ Timeline

| What | Time |
|------|------|
| Run setup script | 5 min |
| Update doc URLs | 2 min |
| Scrape documentation | 5-10 min |
| Index documents | 2 min |
| Test RAG assistant | 5 min |
| **Total** | **~20 min** |

---

## 🎯 3-Step Quick Start

### Step 1: Run Setup Script (Creates Azure Resources)
```powershell
.\SETUP.ps1
```

This automatically:
- Creates Azure AI Search service
- Prompts for Azure OpenAI details
- Creates configuration file (.env)
- Sets up Python environment

### Step 2: Update Documentation URLs
```powershell
notepad .env
```

Change this line to your documentation:
```env
TARGET_URLS=https://your-docs.com,https://your-wiki.com
```

### Step 3: Build & Test
```powershell
python src/scraper.py                    # Scrape docs
python src/azure_search_indexer.py       # Index docs
python src/assistants_rag.py             # Test assistant
```

**That's it!** Ask questions and get answers with citations.

---

## 📚 Full Documentation

Start with the guide that matches your need:

| Document | For You If... |
|----------|---------------|
| **QUICK_START.md** | You want the fast version (5 steps) |
| **README.md** | You want to understand the full project |
| **docs/SETUP_GUIDE.md** | You want detailed step-by-step instructions |
| **docs/CUSTOMIZATION.md** | You want to customize prompts, models, etc. |
| **docs/TROUBLESHOOTING.md** | Something doesn't work |
| **DELIVERY_PACKAGE.md** | You're packaging this for someone else |

---

## 📁 Project Structure

```
techconnect6/                           # ← You are here
├── 00_START_HERE.md                   # ← This file
├── QUICK_START.md                     # 5-step quick start
├── README.md                          # Full documentation
├── DELIVERY_PACKAGE.md                # For sharing
│
├── SETUP.ps1                          # Automated Azure setup
├── requirements.txt                   # Python dependencies
├── .env.example                       # Configuration template
├── .gitignore                         # Git ignore rules
│
├── src/                               # Python source code
│   ├── __init__.py                    # Package init
│   ├── config.py                      # Configuration loader
│   ├── scraper.py                     # Web scraper
│   ├── azure_search_indexer.py        # Search indexer
│   └── assistants_rag.py              # RAG assistant (interactive)
│
├── docs/                              # Documentation
│   ├── SETUP_GUIDE.md                 # Detailed setup (phases 1-5)
│   ├── CUSTOMIZATION.md               # How to customize
│   └── TROUBLESHOOTING.md             # Common issues & solutions
│
└── scraped_data/                      # JSON documents (created by scraper)
```

---

## 🔧 System Requirements

Check before starting:

- [ ] **Azure Subscription** with Azure OpenAI access
- [ ] **Python 3.10+** installed
  ```powershell
  python --version
  ```
- [ ] **PowerShell 5.1+** installed
  ```powershell
  $PSVersionTable.PSVersion
  ```
- [ ] **Azure CLI** installed
  ```powershell
  az --version
  ```
- [ ] **Azure CLI logged in**
  ```powershell
  az account show
  ```

If any are missing, see Prerequisites section below.

---

## 📋 Prerequisites

### 1. Azure Account
- [ ] Have an Azure subscription
- [ ] Can create resources (Admin or Contributor role)

### 2. Azure OpenAI
- [ ] Have Azure OpenAI resource, OR can create one
- [ ] Have a GPT-4/4o deployment, OR can create one
- [ ] Have endpoint URL and API key

### 3. Local Machine
- [ ] Python 3.10+ installed: https://python.org
- [ ] PowerShell 5.1+ (built-in on Windows)
- [ ] Azure CLI installed: https://aka.ms/azurecli
- [ ] Git (optional, for version control)

---

## 🚀 Your First Run

### Prerequisites Check
```powershell
# Verify you have everything
az account show          # Should show your Azure subscription
python --version        # Should show 3.10+
az --version           # Should work
```

### Run Setup
```powershell
# Navigate to folder
cd c:\Users\YourName\Code\techconnect6

# Run automated setup
.\SETUP.ps1
```

This script will:
1. ✅ Check prerequisites (Azure CLI, Python)
2. ✅ Create Azure Resource Group
3. ✅ Create Azure AI Search service (~2 minutes)
4. ✅ Ask for Azure OpenAI details
5. ✅ Create `.env` configuration file
6. ✅ Set up Python virtual environment
7. ✅ Install all Python packages

**Expected output:**
```
╔════════════════════════════════════════════════════════════════╗
║                    ✅ SETUP COMPLETE!                         ║
╚════════════════════════════════════════════════════════════════╝
```

### Configure Documentation URLs
```powershell
# Edit .env with your documentation URLs
notepad .env

# Find this line:
# TARGET_URLS=https://github.com/microsoft/Solution-Accelerators,...

# Change to your documentation:
# TARGET_URLS=https://your-docs.com,https://your-wiki.com
```

### Scrape Documentation
```powershell
python src/scraper.py
```

Wait for output:
```
[+] Scraping Complete
   Pages scraped: 6
   Output directory: scraped_data/
```

### Index Documents
```powershell
python src/azure_search_indexer.py
```

Wait for output:
```
✅ Successfully indexed 6 documents
```

### Test the Assistant
```powershell
python src/assistants_rag.py

Q: What is your documentation about?

🔍 Searching knowledge base... Done!

[LLM response with citations]

**Sources:**
📄 [Document Title](https://url)
📄 [Another Document](https://another-url)

Q: exit
👋 Goodbye!
```

**Success!** You now have a working RAG assistant.

---

## 🎓 How It Works

### Phase 1: Scraping
```
Your Documentation URLs
    ↓
[Playwright Browser] Opens each URL, waits for JavaScript
    ↓
[BeautifulSoup] Extracts clean text (removes nav, scripts, etc.)
    ↓
scraped_data/*.json (Clean JSON documents)
```

### Phase 2: Indexing
```
JSON Documents
    ↓
[Azure Search Manager] Creates index schema
    ↓
[Batch Upload] Uploads all documents
    ↓
Azure Search Index (Full-text searchable)
```

### Phase 3: RAG (Answer Questions)
```
User Question: "How do I configure X?"
    ↓
[Search] Find top 3 relevant documents
    ↓
[Build Context] Format documents with titles & URLs
    ↓
[Azure OpenAI] Send context + question to LLM
    ↓
[Format Response] Answer + Source Citations
```

---

## 📝 Key Files

| File | Purpose |
|------|---------|
| `SETUP.ps1` | Automated Azure setup (run once) |
| `src/scraper.py` | Extracts text from URLs |
| `src/azure_search_indexer.py` | Creates searchable index |
| `src/assistants_rag.py` | Interactive RAG assistant |
| `src/config.py` | Configuration loader |
| `.env` | Your credentials & settings |
| `requirements.txt` | Python dependencies |

---

## ✅ Verify Success

After setup, you should have:

```powershell
# 1. .env file with your configuration
Test-Path .env                                    # Should return True

# 2. Python virtual environment
Test-Path venv                                    # Should return True

# 3. Packages installed
pip list | Select-String "azure|openai|playwright"

# 4. Scraped data (after scraper runs)
(Get-ChildItem scraped_data | Measure-Object).Count  # Should be > 0

# 5. Azure resources (in Azure Portal)
# Search Service should exist and show documents
```

---

## 🔐 Security Notes

- ✅ API keys stored in `.env` file
- ✅ `.env` is in `.gitignore` (never committed to git)
- ✅ Use in development; Azure Managed Identities for production
- ✅ Never commit `.env` to version control

---

## 🎯 Next Steps

### Option A: Quick Test
1. Run `.\SETUP.ps1`
2. Update `.env` with sample documentation URLs
3. Run scraper, indexer, assistant
4. Ask test questions

### Option B: Production Setup
1. Read `docs/SETUP_GUIDE.md` for detailed steps
2. Configure with your actual documentation
3. Customize system prompts (see `docs/CUSTOMIZATION.md`)
4. Deploy to Skillable (see `DELIVERY_PACKAGE.md`)

### Option C: Troubleshooting
If you hit any issues:
1. Check `docs/TROUBLESHOOTING.md` for your error
2. Review `docs/SETUP_GUIDE.md` phases 1-5
3. Verify all `.env` values are correct
4. Run `python src/config.py` to validate configuration

---

## 📞 Support

**Issue** | **Solution**
---------|------------
Setup fails | Run `az login` first, then `.\SETUP.ps1`
Script hangs | Ctrl+C, fix issue, try again
Wrong credentials | Check `.env`, re-run `.\SETUP.ps1`
No documents | Re-run `python src/scraper.py`
Empty answers | Check Azure OpenAI credentials
Rate limiting | Increase tier (S0 has 1 req/sec limit)

See `docs/TROUBLESHOOTING.md` for detailed solutions.

---

## 💡 Tips

1. **Start simple** - Use 2-3 simple documentation URLs first
2. **Test each step** - Scrape → Index → Test separately
3. **Check credentials** - Verify `.env` has all 6 required values
4. **Read error messages** - They usually tell you what's wrong
5. **Check Azure Portal** - Verify services exist and have data

---

## 🎉 Ready to Go!

You have everything you need:

✅ Source code (Python modules in `src/`)  
✅ Setup automation (PowerShell script)  
✅ Configuration template (`.env.example`)  
✅ Complete documentation (README, guides, troubleshooting)  
✅ Dependencies (requirements.txt)  
✅ Customization options  

**Next: Run `.\SETUP.ps1` to create Azure resources!**

---

## 📖 Documentation Quick Links

- **Need quick start?** → [QUICK_START.md](QUICK_START.md)
- **Need detailed setup?** → [docs/SETUP_GUIDE.md](docs/SETUP_GUIDE.md)
- **Want to customize?** → [docs/CUSTOMIZATION.md](docs/CUSTOMIZATION.md)
- **Have an error?** → [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)
- **Full project info?** → [README.md](README.md)
- **Packaging for others?** → [DELIVERY_PACKAGE.md](DELIVERY_PACKAGE.md)

---

**Version**: 1.0  
**Created**: January 2026  
**For**: Skillable (Self-Serve RAG Solution)  

**Let's build!** 🚀
