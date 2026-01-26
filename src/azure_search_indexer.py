import os
import json
import glob
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    SearchIndex,
    SearchField,
    SearchFieldDataType,
    SimpleField,
    SearchableField,
)
from src.config import SEARCH_ENDPOINT, SEARCH_API_KEY, SEARCH_INDEX

class AzureAISearchManager:
    """Manages Azure AI Search index creation and document uploading."""
    
    def __init__(self, service_endpoint: str, api_key: str, index_name: str = "techconnect-index"):
        """
        Initialize Azure AI Search manager.
        
        Args:
            service_endpoint: Azure Search endpoint (https://servicename.search.windows.net)
            api_key: Admin API key
            index_name: Name of the search index
        """
        self.service_endpoint = service_endpoint
        self.index_name = index_name
        self.api_key = api_key
        
        if not api_key:
            raise ValueError("API key is required")
        
        credential = AzureKeyCredential(api_key)
        self.index_client = SearchIndexClient(endpoint=service_endpoint, credential=credential)
        self.search_client = SearchClient(endpoint=service_endpoint, index_name=index_name, credential=credential)
    
    def create_index(self):
        """Create search index with optimized field configuration."""
        fields = [
            SimpleField(name="id", type=SearchFieldDataType.String, key=True),
            SearchableField(name="source_url", type=SearchFieldDataType.String, retrievable=True),
            SearchableField(name="title", type=SearchFieldDataType.String, retrievable=True),
            SearchableField(
                name="content", 
                type=SearchFieldDataType.String,
                analyzer_name="en.microsoft",  # Microsoft English analyzer
                retrievable=True
            ),
            SimpleField(name="timestamp", type=SearchFieldDataType.String, retrievable=True),
            SimpleField(name="char_count", type=SearchFieldDataType.Int32),
            SimpleField(name="word_count", type=SearchFieldDataType.Int32),
        ]
        
        index = SearchIndex(name=self.index_name, fields=fields)
        
        try:
            result = self.index_client.create_index(index)
            print(f"✅ Index '{self.index_name}' created successfully")
            return result
        except Exception as e:
            if "already exists" in str(e):
                print(f"ℹ️  Index '{self.index_name}' already exists")
                return None
            print(f"❌ Error creating index: {str(e)}")
            raise
    
    def index_documents(self, data_dir: str = "scraped_data"):
        """
        Upload documents from JSON files to search index.
        
        Args:
            data_dir: Directory containing scraped JSON files
        """
        documents = []
        json_files = glob.glob(os.path.join(data_dir, "*.json"))
        
        if not json_files:
            print(f"❌ No JSON files found in {data_dir}")
            return
        
        print(f"📄 Found {len(json_files)} files to index\n")
        
        for json_file in json_files:
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                document = {
                    "id": os.path.basename(json_file).replace('.json', ''),
                    "source_url": data.get("source_url", ""),
                    "title": data.get("title", ""),
                    "content": data.get("content", ""),
                    "timestamp": data.get("timestamp", ""),
                    "char_count": data.get("metadata", {}).get("char_count", 0),
                    "word_count": data.get("metadata", {}).get("word_count", 0),
                }
                documents.append(document)
                print(f"   ✓ {document['id']}")
            
            except Exception as e:
                print(f"   ✗ Error loading {json_file}: {str(e)}")
        
        if documents:
            try:
                result = self.search_client.upload_documents(documents)
                print(f"\n✅ Successfully indexed {len(documents)} documents")
                return result
            except Exception as e:
                print(f"❌ Error uploading documents: {str(e)}")
                raise
    
    def search(self, query: str, top: int = 5):
        """Search the index and return results."""
        try:
            results = self.search_client.search(search_text=query, top=top)
            return list(results)
        except Exception as e:
            print(f"❌ Search error: {str(e)}")
            raise

if __name__ == "__main__":
    print("\n" + "="*60)
    print("TechConnect6 - Azure AI Search Indexer")
    print("="*60 + "\n")
    
    try:
        # Validate configuration
        if not SEARCH_API_KEY or not SEARCH_ENDPOINT:
            print("❌ Missing configuration!")
            print("   Set SEARCH_ENDPOINT and SEARCH_API_KEY in .env")
            exit(1)
        
        # Create manager
        manager = AzureAISearchManager(
            service_endpoint=SEARCH_ENDPOINT,
            api_key=SEARCH_API_KEY,
            index_name=SEARCH_INDEX
        )
        
        # Create index
        print("🔨 Creating index...\n")
        manager.create_index()
        
        # Index documents
        print("\n📤 Uploading documents...\n")
        manager.index_documents()
        
        print("\n" + "="*60)
        print("✅ Indexing Complete!")
        print(f"   Index: {SEARCH_INDEX}")
        print(f"   Endpoint: {SEARCH_ENDPOINT}")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\n❌ Fatal error: {str(e)}")
        import traceback
        traceback.print_exc()
        exit(1)
