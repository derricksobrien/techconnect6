# TechConnect6 - Customization Guide

Adapt the RAG solution to your specific needs.

---

## Table of Contents

1. [Change Documentation URLs](#change-documentation-urls)
2. [Customize LLM Behavior](#customize-llm-behavior)
3. [Modify Search Parameters](#modify-search-parameters)
4. [Add Custom Fields](#add-custom-fields)
5. [Use Different Models](#use-different-models)
6. [Integrate with Skillable](#integrate-with-skillable)

---

## Change Documentation URLs

### Update in .env File

**Current:**
```env
TARGET_URLS=https://docs1.com,https://docs2.com
```

**New:**
```env
TARGET_URLS=https://your-docs.com,https://your-wiki.com,https://github.com/yourorg
```

**Rules:**
- Separate with commas (no spaces)
- URLs must be public
- Can add up to 100 URLs
- JavaScript-heavy sites work automatically

### Add More URLs Later

1. Update `TARGET_URLS` in `.env`
2. Re-run scraper: `python src/scraper.py`
3. Re-run indexer: `python src/azure_search_indexer.py`

**Note:** Old documents stay indexed. New ones are added.

---

## Customize LLM Behavior

### Change System Instructions

Edit `src/assistants_rag.py`, around line 60:

**Current:**
```python
system_instructions = """You are a helpful AI assistant that answers questions based on provided documentation.

When responding:
1. Always cite the sources you used
2. Be specific and reference exact sections
3. If you can't answer based on the knowledge base, say so clearly
4. Provide actionable, clear explanations"""
```

**Example - More Formal:**
```python
system_instructions = """You are a technical documentation assistant for enterprise systems.

Guidelines:
1. Provide detailed, technical answers
2. Always include source citations with exact section numbers
3. Format code examples with proper syntax highlighting
4. Cite multiple sources when applicable
5. Flag any assumptions or limitations
6. Use technical terminology appropriately"""
```

**Example - More Conversational:**
```python
system_instructions = """You are a friendly, helpful documentation guide.

When answering:
1. Use simple, non-technical language when possible
2. Provide practical examples
3. Include where to find more information
4. Ask clarifying questions if needed
5. Be encouraging and supportive"""
```

### Change Response Length

Edit line ~190 in `src/assistants_rag.py`:

```python
# Change the search result preview length
content_preview = doc['content'][:500]  # Change 500 to 1000 for more context
```

---

## Modify Search Parameters

### Change Number of Results

Edit line ~130 in `src/assistants_rag.py`:

**Current (top 3):**
```python
docs = self.search_knowledge_base(question, top_k=3)
```

**More results (top 5):**
```python
docs = self.search_knowledge_base(question, top_k=5)
```

**Fewer results (top 1):**
```python
docs = self.search_knowledge_base(question, top_k=1)
```

### Adjust Search Fields

Edit `src/azure_search_indexer.py` to search different fields.

**Current:**
```python
results = self.search_client.search(
    search_text=query,
    select=["source_url", "title", "content"],
    top=top_k
)
```

**Search titles only:**
```python
results = self.search_client.search(
    search_text=query,
    select=["title"],
    search_fields=["title"],  # Add this
    top=top_k
)
```

---

## Add Custom Fields

### Add Metadata to Documents

Edit `src/scraper.py` to add custom fields:

**Current metadata:**
```python
"metadata": {
    "char_count": len(text_content),
    "word_count": len(text_content.split())
}
```

**Add category and version:**
```python
"metadata": {
    "char_count": len(text_content),
    "word_count": len(text_content.split()),
    "category": "api-reference",  # Add custom field
    "version": "2.0",
    "language": "en"
}
```

### Update Index Schema

Edit `src/azure_search_indexer.py`, update `create_index()`:

**Before:**
```python
SimpleField(name="word_count", type=SearchFieldDataType.Int32),
```

**After:**
```python
SimpleField(name="word_count", type=SearchFieldDataType.Int32),
SearchableField(name="category", type=SearchFieldDataType.String, retrievable=True),
SearchableField(name="version", type=SearchFieldDataType.String, retrievable=True),
SearchableField(name="language", type=SearchFieldDataType.String, retrievable=True),
```

---

## Use Different Models

### Switch to GPT-4

Edit `src/config.py`:

**Current:**
```python
AOAI_DEPLOYMENT = os.getenv('AOAI_DEPLOYMENT', 'gpt4o-mini-deployment')
```

**Update .env to:**
```env
AOAI_DEPLOYMENT=gpt4-deployment
```

Or change default in config.py:
```python
AOAI_DEPLOYMENT = os.getenv('AOAI_DEPLOYMENT', 'gpt4-deployment')
```

### Adjust Temperature & Tokens

Edit `src/assistants_rag.py` (note: Assistants API doesn't expose these directly, but you can modify in future versions):

For more control, switch to Chat Completions:

```python
response = self.aoai_client.chat.completions.create(
    model=AOAI_DEPLOYMENT,
    messages=[
        {"role": "system", "content": system_instructions},
        {"role": "user", "content": user_message}
    ],
    temperature=0.5,  # Lower = more focused, Higher = more creative
    max_tokens=500,   # Response length limit
)
```

---

## Integrate with Skillable

### Export Configuration

When handing off to Skillable, provide:

**1. Environment Variables (.env)**
```
AOAI_ENDPOINT=https://xxx.openai.azure.com/
AOAI_API_KEY=xxx
AOAI_DEPLOYMENT=xxx
SEARCH_ENDPOINT=https://xxx.search.windows.net
SEARCH_API_KEY=xxx
SEARCH_INDEX=techconnect-index
```

**2. Documentation URLs**
```
TARGET_URLS=url1,url2,url3
```

**3. Azure Resources**
- Search Service Name
- Search Endpoint
- Resource Group
- AOAI Service Details

### Customize for Skillable Audience

**In src/assistants_rag.py**, update system instructions for Skillable:

```python
system_instructions = """You are a Skillable learning assistant.

Your role:
1. Help learners understand concepts covered in the documentation
2. Provide step-by-step guidance
3. Include learning resources and references
4. Encourage exploration and experimentation
5. Always cite the source material"""
```

### Add Skillable-Specific Commands

Edit `src/assistants_rag.py` main loop:

```python
if question.lower() == 'hint':
    print("Here's a hint from the documentation...")
    # Show search results without LLM
    docs = assistant.search_knowledge_base(last_question)
    for doc in docs:
        print(f"📄 {doc['title']}: {doc['source_url']}")
    continue

if question.lower() == 'explain':
    print("Let me search for more detailed explanations...")
    # Modify search to return more results
    continue
```

---

## Advanced Customization

### Use Custom Analyzer

Edit `src/azure_search_indexer.py`:

**Current (English):**
```python
SearchableField(
    name="content", 
    type=SearchFieldDataType.String,
    analyzer_name="en.microsoft",
    retrievable=True
)
```

**Different language (e.g., Spanish):**
```python
SearchableField(
    name="content", 
    type=SearchFieldDataType.String,
    analyzer_name="es.microsoft",  # Spanish
    retrievable=True
)
```

### Add Semantic Search

For semantic (meaning-based) search, modify search call:

```python
results = self.search_client.search(
    search_text=query,
    select=["source_url", "title", "content"],
    semantic_configuration_name="default",  # Add this
    query_type="semantic",  # Add this
    top=top_k
)
```

### Implement Conversation Memory

The Assistants API handles this automatically through threads. For custom memory:

```python
# Save conversation history
self.conversation_history = []
self.conversation_history.append({
    "question": question,
    "answer": response,
    "timestamp": datetime.now()
})

# Load history in prompt
history_text = "\n".join([f"Q: {h['question']}\nA: {h['answer']}" for h in self.conversation_history])
```

---

## Testing Your Customizations

### Test Configuration
```powershell
python src/config.py
```

### Test Scraper with New Settings
```powershell
python src/scraper.py
```

### Test Indexer with New Schema
```powershell
python src/azure_search_indexer.py
```

### Test Assistant with New Instructions
```powershell
python src/assistants_rag.py
```

---

## Performance Tuning

### Speed Up Scraping
```env
SCRAPER_MAX_PAGES=50  # Limit number of pages
SCRAPER_TIMEOUT=20000  # Reduce timeout from 30000
```

### Reduce Index Size
Edit `src/scraper.py`:
```python
# Truncate content
text_content = text_content[:5000]  # Limit to 5000 chars
```

### Cache Search Results
```python
# In assistants_rag.py
self.search_cache = {}

def search_knowledge_base(self, query, top_k=3):
    if query in self.search_cache:
        return self.search_cache[query]
    results = list(self.search_client.search(...))
    self.search_cache[query] = results
    return results
```

---

## Rollback Changes

If customizations break the solution:

1. Restore from git: `git checkout src/assistants_rag.py`
2. Or restore backups: `cp src/assistants_rag.py.bak src/assistants_rag.py`
3. Re-run tests: `python src/assistants_rag.py`

---

## Common Customization Scenarios

### Scenario 1: Add FAQ Support
```python
# Load FAQs and add to context
faqs = load_faqs("faqs.json")
faq_text = format_faqs(faqs)
user_message = f"{faq_text}\n\n{user_message}"
```

### Scenario 2: Multi-Language Support
```python
# Detect language and translate
language = detect_language(question)
if language != "en":
    question = translate(question, language, "en")
```

### Scenario 3: Document Ranking
```python
# Use custom ranking
results = search_knowledge_base(question)
ranked = rank_by_relevance(results)
```

---

## Next Steps

- Test customizations in development
- Update `.env` with new URLs
- Re-scrape and re-index
- Validate with test questions
- Document changes in `docs/CUSTOM.md`

---

See **SETUP_GUIDE.md** for basic setup and **TROUBLESHOOTING.md** for common issues.
