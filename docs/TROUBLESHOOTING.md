# TechConnect6 - Troubleshooting Guide

Common issues and solutions.

---

## Setup Issues

### ❌ "Not logged into Azure"

**Error:**
```
❌ Not logged into Azure. Run: az login
```

**Solution:**
```powershell
az login
```

This opens a browser to authenticate with your Azure account.

---

### ❌ "Azure CLI not found"

**Error:**
```
❌ 'az' not found. Please install it first.
```

**Solution:**
1. Download Azure CLI: https://aka.ms/azurecli
2. Run installer
3. Restart PowerShell
4. Verify: `az --version`

---

### ❌ "Search service creation failed"

**Error:**
```
❌ Search service creation failed. Trying alternate name...
```

**Solution:**
- This is normal; the script auto-retries with a different name
- Wait for it to complete
- If it hangs, Ctrl+C and try again

**If persistent:**
```powershell
# Try with different location
.\SETUP.ps1 -Location "westus2"
```

---

### ❌ "Azure OpenAI connection failed"

**Error:**
```
❌ Connection test failed. Check your endpoint, key, and deployment name.
```

**Solution:**
1. Verify endpoint format:
   ```
   ✅ Correct: https://myservice.openai.azure.com/
   ❌ Wrong: myservice.openai.azure.com (missing https://)
   ❌ Wrong: https://myservice.openai.azure.com (missing trailing /)
   ```

2. Verify API key length:
   ```powershell
   # Key should be 128+ characters
   $key = "your-api-key-here"
   $key.Length
   ```

3. Verify deployment name matches exactly:
   ```
   ✅ gpt4o-mini-deployment
   ❌ gpt4-mini (wrong name)
   ❌ GPT4O-Mini-Deployment (wrong case)
   ```

4. Verify service exists:
   ```powershell
   az cognitiveservices account list --resource-group mygroup
   ```

---

### ❌ "Python not found"

**Error:**
```
❌ 'python' not found. Please install it first.
```

**Solution:**
1. Download Python: https://python.org (3.10+)
2. During installation, check "Add Python to PATH"
3. Restart PowerShell
4. Verify: `python --version`

---

## Configuration Issues

### ❌ "AOAI_API_KEY not set in .env"

**Error:**
```
❌ AOAI_API_KEY not set in .env
```

**Solution:**
```powershell
# Check if .env exists
Test-Path .env

# View .env content
cat .env

# Re-run setup to recreate it
.\SETUP.ps1
```

---

### ❌ "Configuration file not found"

**Error:**
```
❌ Missing configuration. See .env.example
```

**Solution:**
```powershell
# Copy template
Copy-Item .env.example .env

# Edit with your values
notepad .env
```

---

## Scraping Issues

### ❌ "Scraper hangs on a URL"

**Symptoms:**
- Scraper starts but stops at one URL
- No output for 2+ minutes

**Solution:**

1. **Check URL accessibility:**
   ```powershell
   # Open URL in browser to verify it loads
   Start-Process "https://your-url.com"
   ```

2. **Increase timeout:**
   ```env
   SCRAPER_TIMEOUT=60000  # Increase from 30000
   ```

3. **Skip problematic URLs:**
   - Remove from TARGET_URLS
   - Re-run scraper

4. **Check for authentication:**
   - Some sites require login
   - Use public URLs only

---

### ❌ "No JSON files created"

**Symptoms:**
- Scraper runs but `scraped_data/` is empty

**Solution:**

1. **Check directory exists:**
   ```powershell
   ls scraped_data/
   ```

2. **Re-run scraper:**
   ```powershell
   python src/scraper.py
   ```

3. **Check file permissions:**
   ```powershell
   # Verify you can write to directory
   Test-Path -PathType Container scraped_data/
   ```

4. **Check URLs in config:**
   ```powershell
   python src/config.py  # Shows TARGET_URLS
   ```

---

### ❌ "Playwright browser not found"

**Error:**
```
Error: Chromium browser not found
```

**Solution:**
```powershell
# Install Playwright browsers
python -m playwright install
```

---

## Indexing Issues

### ❌ "No JSON files found in scraped_data"

**Error:**
```
❌ No JSON files found in scraped_data
```

**Solution:**

1. **Verify scraper ran:**
   ```powershell
   ls scraped_data/ | wc -l  # Shows number of files
   ```

2. **Re-run scraper:**
   ```powershell
   python src/scraper.py
   ```

3. **Check file format:**
   ```powershell
   # Should be valid JSON
   cat scraped_data/somefile.json | jq '.'
   ```

---

### ❌ "SEARCH_ENDPOINT not set"

**Error:**
```
❌ SEARCH_ENDPOINT not set in .env
```

**Solution:**
```powershell
# Check .env
cat .env | Select-String "SEARCH"

# Verify Search service exists in Azure Portal
# https://portal.azure.com → Search Services

# Update .env if missing
notepad .env
```

---

### ❌ "Index already exists"

**Message:**
```
ℹ️  Index 'techconnect-index' already exists
```

**This is normal** on subsequent runs. The indexer reuses the existing index.

**To create a new index:**
```powershell
# Delete old index (in Azure Portal or via CLI)
az search index delete --resource-group mygroup --service-name mysearch --index-name techconnect-index

# Re-run indexer
python src/azure_search_indexer.py
```

---

### ❌ "Authentication failed" to Search

**Error:**
```
❌ Error uploading documents: Authentication failed
```

**Solution:**

1. **Verify API key is admin key (not query key):**
   ```powershell
   # Check in .env
   cat .env | Select-String "SEARCH_API_KEY"
   
   # Should be admin key (from Azure Portal → Keys)
   ```

2. **Verify endpoint format:**
   ```
   ✅ https://mysearch.search.windows.net
   ❌ mysearch.search.windows.net (missing https://)
   ```

3. **Regenerate key:**
   ```powershell
   # In Azure Portal:
   # Search Service → Keys → Regenerate Admin Key
   
   # Update .env
   notepad .env
   ```

---

## Search & Assistant Issues

### ❌ "Connection refused" to Search

**Error:**
```
❌ Search error: Connection refused
```

**Solution:**

1. **Verify service is running:**
   ```powershell
   # Check Azure Portal
   # Search Service → Status should be "Running"
   ```

2. **Verify firewall rules:**
   ```powershell
   # If restricted by IP:
   # Search Service → Networking → Add your IP
   ```

3. **Check network:**
   ```powershell
   # Test connectivity
   Invoke-WebRequest "https://mysearch.search.windows.net" -UseBasicParsing
   ```

---

### ❌ "No documents found" in search

**Symptoms:**
- Search returns 0 results
- Assistant says "No relevant documents"

**Solution:**

1. **Verify documents were indexed:**
   ```powershell
   # In Azure Portal:
   # Search Service → Indexes → techconnect-index
   # Should show "Documents: N" (N > 0)
   ```

2. **Re-run indexer:**
   ```powershell
   python src/azure_search_indexer.py
   ```

3. **Check Search Index details:**
   ```powershell
   # In Azure Portal, verify:
   # - Index exists
   # - Document count > 0
   # - Fields are configured
   ```

---

### ❌ "Assistant returns empty answers"

**Symptoms:**
- "No response from assistant"
- Or very short, meaningless responses

**Solution:**

1. **Verify Azure OpenAI:**
   ```powershell
   python src/config.py
   # Check AOAI_ENDPOINT and AOAI_DEPLOYMENT
   ```

2. **Test AOAI connection:**
   ```powershell
   # In Azure Portal:
   # Azure OpenAI → Test chat completions
   ```

3. **Check deployment is available:**
   ```powershell
   # Azure Portal → Azure OpenAI → Deployments
   # Your deployment should show "Succeeded"
   ```

4. **Check quota:**
   ```powershell
   # Azure Portal → Azure OpenAI → Quotas
   # Should show available quota
   ```

---

### ❌ "Rate limiting" error

**Error:**
```
HTTP 429: Too many requests
```

**Solution:**

1. **If using S0 tier (low quota):**
   - Wait 10+ seconds between requests
   - Or upgrade Search/AOAI to higher tier

2. **For production:**
   ```powershell
   # Upgrade Search SKU
   az search service update --name mysearch --resource-group mygroup --sku standard
   
   # Or upgrade AOAI to S1
   # In Azure Portal → Azure OpenAI → Manage
   ```

---

### ❌ "Assistant run failed"

**Error:**
```
❌ Assistant run failed: xxx
```

**Solution:**

1. **Check assistant configuration:**
   ```powershell
   # In Azure OpenAI Studio:
   # Assistants → Your Assistant
   # Verify settings and model are correct
   ```

2. **Reset conversation:**
   ```
   Q: reset
   ```

3. **Restart assistant:**
   ```powershell
   # Exit (Ctrl+C) and restart
   python src/assistants_rag.py
   ```

---

## Performance Issues

### ⚠️ Scraper is slow

**Solution:**
```env
# Reduce number of pages
SCRAPER_MAX_PAGES=10

# Or reduce timeout
SCRAPER_TIMEOUT=20000

# Or reduce URLs
TARGET_URLS=url1,url2
```

---

### ⚠️ Indexing takes too long

**Solution:**
1. Use smaller documents (edit scraper)
2. Reduce number of documents
3. Check network speed

---

### ⚠️ Assistant responses are slow

**Solution:**
```python
# In assistants_rag.py
# Reduce search results
docs = self.search_knowledge_base(question, top_k=1)

# Or reduce context preview
content_preview = doc['content'][:250]  # Reduce from 500
```

---

## Integration Issues

### ❌ "Cannot import azure modules"

**Error:**
```
ModuleNotFoundError: No module named 'azure'
```

**Solution:**
```powershell
# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

---

### ❌ "Python version too old"

**Error:**
```
SyntaxError: invalid syntax (on f-strings, etc.)
```

**Solution:**
```powershell
# Check Python version
python --version

# Need 3.10+; upgrade from python.org
# Then update PATH and restart PowerShell
```

---

## General Troubleshooting

### 🔍 Enable Verbose Logging

Edit any Python file:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### 🔍 Check Environment Variables

```powershell
# View all environment variables
Get-ChildItem Env: | Select Name, Value | Where {$_.Name -like "*AOAI*" -or $_.Name -like "*SEARCH*"}
```

### 🔍 Validate JSON

```powershell
# Check if JSON is valid
$json = Get-Content "scraped_data/file.json" | ConvertFrom-Json
$json | ConvertTo-Json  # Will error if invalid
```

### 🔍 Test Azure CLI

```powershell
# Verify subscription
az account show

# List resources
az resource list --resource-group mygroup
```

---

## Still Stuck?

1. **Check error message carefully** - includes what's missing
2. **Review SETUP_GUIDE.md** - ensure all steps completed
3. **Verify .env file** - all 6 values present
4. **Test each component** independently:
   - `python src/config.py` (config)
   - `python src/scraper.py` (scraping)
   - `python src/azure_search_indexer.py` (indexing)
   - `python src/assistants_rag.py` (RAG)

---

**For additional help, see:**
- `docs/SETUP_GUIDE.md` - Detailed setup
- `docs/CUSTOMIZATION.md` - Advanced usage
- `README.md` - Project overview
