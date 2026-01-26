# TechConnect6 Quick Start Card

**TechConnect6** - Build a grounded AI assistant that searches your documentation and answers questions with source citations.

---

## 1️⃣ Setup (5 min)

```powershell
cd techconnect6
.\SETUP.ps1
```

The script creates:
- ✅ Azure AI Search service
- ✅ Configuration file (.env)
- ✅ Python virtual environment
- ✅ All dependencies

---

## 2️⃣ Configure (2 min)

Edit `.env` and update documentation URLs:

```env
TARGET_URLS=https://your-docs.com,https://your-wiki.com
```

---

## 3️⃣ Scrape (5-10 min)

```powershell
python src/scraper.py
```

Creates `scraped_data/*.json` files with extracted content.

---

## 4️⃣ Index (2 min)

```powershell
python src/azure_search_indexer.py
```

Uploads documents to Azure AI Search.

---

## 5️⃣ Test (5 min)

```powershell
python src/assistants_rag.py

Q: What is your main documentation about?
Q: exit
```

Assistant answers questions with source citations.

---

## 📊 Project Structure

```
techconnect6/
├── src/                           # Python source code
│   ├── config.py                  # Configuration
│   ├── scraper.py                 # Web scraper
│   ├── azure_search_indexer.py    # Search indexer
│   └── assistants_rag.py          # RAG assistant
├── docs/                          # Documentation
│   ├── SETUP_GUIDE.md             # Detailed setup
│   ├── CUSTOMIZATION.md           # How to customize
│   └── TROUBLESHOOTING.md         # Common issues
├── .env                           # Your configuration (auto-created)
├── README.md                      # Full documentation
└── SETUP.ps1                      # Automated setup script
```

---

## 🔧 Key Files

| File | Purpose |
|------|---------|
| `SETUP.ps1` | Automated Azure setup (run once) |
| `src/scraper.py` | Extracts text from URLs |
| `src/azure_search_indexer.py` | Indexes documents |
| `src/assistants_rag.py` | Interactive RAG assistant |
| `.env` | Configuration (API keys, URLs) |

---

## 📝 Commands

```powershell
# One-time setup
.\SETUP.ps1

# Scrape documentation
python src/scraper.py

# Index documents
python src/azure_search_indexer.py

# Run assistant
python src/assistants_rag.py

# Validate configuration
python src/config.py
```

---

## ⚙️ What's Included

✅ **Async Web Scraper** (Playwright + BeautifulSoup)  
✅ **Full-Text Search** (Azure AI Search)  
✅ **LLM Integration** (Azure OpenAI Assistants)  
✅ **Citation Support** (Source tracking)  
✅ **Automated Setup** (PowerShell script)  
✅ **Error Handling** (Graceful degradation)  
✅ **Complete Docs** (Setup, troubleshooting, customization)  

---

## 🚀 Example Usage

```
Q: What are the key features?

🔍 Searching knowledge base... Done!

Based on the documentation, the key features are:
- Feature 1: Description
- Feature 2: Description
- Feature 3: Description

**Sources:**
📄 [Feature Overview](https://docs.example.com/features)
📄 [Getting Started Guide](https://docs.example.com/guide)

Q: How do I implement this?

🔍 Searching knowledge base... Done!

[Answer with implementation details...]

**Sources:**
📄 [Implementation Guide](https://docs.example.com/implement)
📄 [API Reference](https://docs.example.com/api)

Q: exit
👋 Goodbye!
```

---

## ❓ Troubleshooting

| Issue | Solution |
|-------|----------|
| Setup fails | Run `az login` first |
| No documents indexed | Re-run `python src/scraper.py` |
| Assistant returns empty | Check Azure OpenAI credentials |
| Scraper hangs | Increase timeout in `.env` |

See `docs/TROUBLESHOOTING.md` for detailed solutions.

---

## 📖 Full Documentation

- **README.md** - Complete overview and features
- **docs/SETUP_GUIDE.md** - Step-by-step setup
- **docs/CUSTOMIZATION.md** - How to adapt the solution
- **docs/TROUBLESHOOTING.md** - Common issues & fixes

---

## 🎯 Next Steps

1. Run `.\SETUP.ps1` (creates Azure resources)
2. Update `.env` with your documentation URLs
3. Run `python src/scraper.py` (extract content)
4. Run `python src/azure_search_indexer.py` (index)
5. Run `python src/assistants_rag.py` (test)

**You're ready to build!** 🎉
