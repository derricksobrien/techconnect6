# TechConnect6 - Detailed Setup Guide

Complete step-by-step instructions for building your RAG solution.

---

## Prerequisites Checklist

Before starting, verify you have:

- [ ] **Azure Account** with Azure subscription access
- [ ] **Azure OpenAI** resource (or access to create one)
  - [ ] Endpoint URL (e.g., `https://xxx.openai.azure.com`)
  - [ ] API key (128+ characters)
  - [ ] Deployment name (e.g., `gpt4o-mini-deployment`)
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
- [ ] **Azure CLI Logged In**
  ```powershell
  az account show
  ```

---

## Phase 1: Automated Setup (5 minutes)

### 1.1 Open PowerShell
```powershell
# Navigate to project directory
cd C:\Users\YourName\Code\techconnect6
```

### 1.2 Run Setup Script
```powershell
.\SETUP.ps1
```

**What this does:**
- ✅ Validates Azure CLI & Python
- ✅ Creates Azure Resource Group
- ✅ Creates Azure AI Search service (takes ~2 min)
- ✅ Prompts for Azure OpenAI details
- ✅ Tests Azure OpenAI connection
- ✅ Creates `.env` configuration file
- ✅ Sets up Python virtual environment
- ✅ Installs dependencies

**Expected output:**
```
✅ SETUP COMPLETE!

📋 Next Steps:
1️⃣  UPDATE YOUR DOCUMENTATION URLS
2️⃣  SCRAPE YOUR DOCUMENTATION
3️⃣  INDEX THE DOCUMENTS
4️⃣  TEST THE RAG ASSISTANT
```

### 1.3 Verify Configuration
```powershell
# Check .env was created
cat .env | head -10
```

---

## Phase 2: Configure Documentation URLs (2 minutes)

### 2.1 Edit .env File
```powershell
# Open .env in your editor
notepad .env

# Or use VS Code
code .env
```

### 2.2 Update TARGET_URLS
Find this section and replace with YOUR documentation:

**Before:**
```env
TARGET_URLS=https://github.com/microsoft/Solution-Accelerators,https://aka.ms/csaGoldStandards
```

**After (example):**
```env
TARGET_URLS=https://docs.yourcompany.com,https://wiki.yourcompany.com,https://github.com/yourorg/docs
```

**Tips:**
- Separate URLs with commas (no spaces)
- Can add up to 100 URLs
- URLs must be public (no authentication)
- JavaScript-heavy sites are handled automatically

### 2.3 Save File
Save and close your editor.

---

## Phase 3: Scrape Documentation (5-10 minutes)

### 3.1 Activate Python Environment
```powershell
.\venv\Scripts\Activate.ps1
```

### 3.2 Run Scraper
```powershell
python src/scraper.py
```

**What happens:**
1. Launches headless Chromium browser
2. Visits each URL
3. Waits for JavaScript to load (networkidle)
4. Extracts clean text
5. Saves JSON files to `scraped_data/`

**Expected output:**
```
============================================================
TechConnect6 - Documentation Web Scraper
============================================================

Scraping 6 URLs...

[*] Scraping: https://docs.yourcompany.com
[+] Saved: docs_yourcompany_com.json

[*] Scraping: https://wiki.yourcompany.com
[+] Saved: wiki_yourcompany_com.json

...

============================================================
[+] Scraping Complete
   Pages scraped: 6
   Output directory: scraped_data/
============================================================
```

### 3.3 Verify Scraping
```powershell
# List scraped files
ls scraped_data/

# Check one file
cat scraped_data/docs_yourcompany_com.json | jq '.' | head -20
```

Each JSON file should have:
```json
{
  "source_url": "https://...",
  "title": "Page Title",
  "timestamp": "2026-01-26T...",
  "content": "cleaned text content...",
  "metadata": {
    "char_count": 5000,
    "word_count": 1000
  }
}
```

---

## Phase 4: Index Documents (2 minutes)

### 4.1 Run Indexer
```powershell
python src/azure_search_indexer.py
```

**What happens:**
1. Connects to Azure Search
2. Creates index schema (`techconnect-index`)
3. Reads all JSON files from `scraped_data/`
4. Batch uploads documents to Azure Search
5. Makes documents searchable

**Expected output:**
```
============================================================
TechConnect6 - Azure AI Search Indexer
============================================================

🔨 Creating index...

✅ Index 'techconnect-index' created successfully

📤 Uploading documents...

📄 Found 6 files to index

   ✓ docs_yourcompany_com
   ✓ wiki_yourcompany_com
   ✓ ...

✅ Successfully indexed 6 documents

============================================================
✅ Indexing Complete!
   Index: techconnect-index
   Endpoint: https://your-search.search.windows.net
============================================================
```

### 4.2 Verify in Azure Portal

1. Go to https://portal.azure.com
2. Find your **Resource Group** (from SETUP.ps1 output)
3. Open **Search Service** (named like `search-12345`)
4. Click **Indexes** → `techconnect-index`
5. Should show **Document Count** > 0

---

## Phase 5: Test the RAG Assistant (5 minutes)

### 5.1 Start Interactive Assistant
```powershell
python src/assistants_rag.py
```

**Expected output:**
```
======================================================================
🤖 TechConnect6 - Assistants RAG Solution
======================================================================
Ask questions about your documentation.
Type 'reset' to start a new conversation, 'exit' to quit.

🔗 Using Assistant: asst_abc123def456
📌 Thread ID: thread_xyz789

Q: 
```

### 5.2 Ask Questions
```
Q: What is your main documentation about?

🔍 Searching knowledge base... Done!

Based on the provided knowledge base from your documentation:

[LLM response here]

**Sources:**
📄 [Page Title 1](https://docs.yourcompany.com/page1)
📄 [Page Title 2](https://wiki.yourcompany.com/page2)

Q: What are the key features?

🔍 Searching knowledge base... Done!

[More answers...]

Q: exit

👋 Goodbye!
```

### 5.3 Test Scenarios

Try these question types:

**Configuration Questions:**
```
Q: How do I set up the system?
Q: What are the configuration options?
Q: How do I deploy this?
```

**Conceptual Questions:**
```
Q: What is RAG?
Q: Explain the architecture
Q: What are best practices?
```

**Implementation Questions:**
```
Q: Show me an example of how to use this
Q: What are the limitations?
Q: How do I troubleshoot X?
```

### 5.4 Reset Conversation
```
Q: reset

✅ Conversation reset - new thread created
Q: 
```

---

## 🎉 Success!

You now have a working RAG solution:

✅ **Scraped** your documentation (JSON files)  
✅ **Indexed** documents (Azure Search)  
✅ **Created** RAG assistant (Azure OpenAI)  
✅ **Tested** with live questions  

---

## What's Running

| Component | What It Does | Technology |
|-----------|-----------|-----------|
| **Scraper** | Extracts clean text from your URLs | Playwright + BeautifulSoup |
| **Indexer** | Makes content searchable | Azure AI Search |
| **Assistant** | Answers questions with citations | Azure OpenAI Assistants API |

---

## Next Steps

### Option A: Customize the Solution
See `docs/CUSTOMIZATION.md` to:
- Change the system prompt
- Modify search parameters
- Add custom instructions
- Configure different models

### Option B: Deploy to Production
- Use Azure Managed Identities (no API keys)
- Add role-based access control
- Set up CI/CD pipeline
- Monitor usage and costs

### Option C: Integrate into Skillable
Provide Skillable with:
- `.env` values (endpoints, API keys)
- Documentation URLs (from `src/config.py`)
- Azure resources created (search service, etc.)

---

## Troubleshooting

### Setup Script Issues

**Error: "Not logged into Azure"**
```powershell
az login
```

**Error: "Search service creation failed"**
- Try again (might be temporary service issue)
- Or choose different region: `.\SETUP.ps1 -Location "westus"`

**Error: "Azure OpenAI connection failed"**
- Verify endpoint URL format: `https://xxx.openai.azure.com/`
- Verify API key is 128+ characters
- Verify deployment name matches exactly

### Scraper Issues

**Scraper hangs**
- Check if URL requires authentication (must be public)
- Try simpler documentation URLs first
- Increase timeout: `SCRAPER_TIMEOUT=60000` in `.env`

**"No content found" errors**
- URLs might have unusual HTML structure
- Try different documentation sources
- Check page loads in browser

### Indexer Issues

**"No JSON files found"**
- Check if scraper ran successfully
- Verify `scraped_data/` folder exists
- Check file permissions

**"Index already exists"**
- This is normal on second run
- Indexer reuses existing index

### Assistant Issues

**"Connection refused"**
- Verify Azure Search credentials
- Check Search service exists in Azure Portal
- Verify API key is admin key (not query key)

**"No relevant documents found"**
- Ensure indexer ran and uploaded documents
- Check index in Azure Portal shows documents
- Try searching with broader terms

**"LLM returns empty answers"**
- Verify AOAI endpoint and API key
- Verify deployment name matches exactly
- Check AOAI service has available quota

---

## Support

For detailed help:
- **Setup Issues**: Review Phase 1-5 above
- **Common Errors**: See `docs/TROUBLESHOOTING.md`
- **Customization**: See `docs/CUSTOMIZATION.md`
- **Architecture**: See README.md

---

## Quick Command Reference

```powershell
# Setup (one time)
.\SETUP.ps1

# Scrape documentation
python src/scraper.py

# Index documents
python src/azure_search_indexer.py

# Test assistant
python src/assistants_rag.py

# Check configuration
python src/config.py

# List scraped files
ls scraped_data/

# View a file
cat scraped_data/filename.json | jq '.'
```

---

**You're all set!** Continue with Phase 5 to start asking questions.
