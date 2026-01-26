"""
RAG Assistant using Azure OpenAI Assistants API

This version uses the Assistants playground (more user-friendly for Skillable).
Assistants handle conversation history and retrieval automatically.

Requires:
- Azure OpenAI with Assistants API enabled
- Assistant ID from Azure OpenAI Studio
- Azure AI Search configured for retrieval
"""

from openai import AzureOpenAI
from azure.search.documents import SearchClient
from azure.core.credentials import AzureKeyCredential
import time
import json

from src.config import (
    AOAI_ENDPOINT, AOAI_API_KEY, AOAI_DEPLOYMENT, AOAI_API_VERSION,
    SEARCH_ENDPOINT, SEARCH_API_KEY, SEARCH_INDEX
)


class AssistantRAGSolution:
    """
    RAG Solution using Azure OpenAI Assistants.
    
    Key difference from chat completions:
    - Assistants manage conversation history automatically
    - Thread-based conversation (better for multi-turn Q&A)
    - File search and code interpreter built-in
    """
    
    def __init__(self, assistant_id: str = None):
        """
        Initialize RAG assistant.
        
        Args:
            assistant_id: Pre-configured Assistant ID from Azure OpenAI Studio
                         If None, creates a new assistant (requires AOAI_DEPLOYMENT)
        """
        self.aoai_client = AzureOpenAI(
            api_key=AOAI_API_KEY,
            api_version=AOAI_API_VERSION,
            azure_endpoint=AOAI_ENDPOINT
        )
        
        self.search_client = SearchClient(
            endpoint=SEARCH_ENDPOINT,
            index_name=SEARCH_INDEX,
            credential=AzureKeyCredential(SEARCH_API_KEY)
        )
        
        self.assistant_id = assistant_id
        self.thread_id = None
        
        # If no assistant_id provided, create one
        if not self.assistant_id:
            self._create_assistant()
        
        # Create conversation thread
        self._create_thread()
    
    def _create_assistant(self):
        """Create a new assistant with RAG instructions."""
        print("🤖 Creating new assistant...")
        
        system_instructions = """You are a helpful AI assistant that answers questions based on provided documentation.

When responding:
1. Always cite the sources you used (include document titles and URLs)
2. Be specific and reference exact sections when possible
3. If you can't answer based on the knowledge base, say so clearly
4. Provide actionable, clear explanations"""
        
        try:
            assistant = self.aoai_client.beta.assistants.create(
                name="TechConnect RAG Assistant",
                description="Grounded AI assistant powered by documentation search",
                instructions=system_instructions,
                model=AOAI_DEPLOYMENT,
            )
            
            self.assistant_id = assistant.id
            print(f"[+] Assistant created: {self.assistant_id}")
            print(f"    Save this ID for future use!")
            
            return self.assistant_id
        except Exception as e:
            print(f"[!] Warning: Could not create assistant: {e}")
            print(f"[!] Using chat-based fallback instead")
            print(f"[!] To use Assistants, create one in Azure OpenAI Studio and pass assistant_id parameter")
            raise
    
    def _create_thread(self):
        """Create a new conversation thread."""
        thread = self.aoai_client.beta.threads.create()
        self.thread_id = thread.id
        print(f"✅ Conversation thread created: {self.thread_id}")
    
    def search_knowledge_base(self, query: str, top_k: int = 3) -> list:
        """
        Search the knowledge base for relevant documents.
        
        Args:
            query: Search query from user
            top_k: Number of results to return
            
        Returns:
            List of search results with context
        """
        try:
            results = self.search_client.search(
                search_text=query,
                select=["source_url", "title", "content"],
                top=top_k
            )
            return list(results)
        except Exception as e:
            print(f"❌ Search error: {e}")
            return []
    
    def ask(self, question: str, use_search: bool = True) -> str:
        """
        Ask the assistant a question with optional knowledge base search.
        
        Args:
            question: User question
            use_search: Whether to search knowledge base for context
            
        Returns:
            Assistant response with citations
        """
        # Step 1: Search knowledge base if enabled
        context_text = ""
        sources = []
        
        if use_search:
            print("🔍 Searching knowledge base...", end="", flush=True)
            docs = self.search_knowledge_base(question)
            print(" Done!")
            
            if docs:
                context_text = self._build_context(docs)
                sources = [{"title": doc["title"], "url": doc["source_url"]} for doc in docs]
            else:
                print("⚠️  No relevant documents found. Using assistant's general knowledge.")
        
        # Step 2: Build the message with context
        user_message = question
        if context_text:
            user_message = f"""Based on the following knowledge base:

{context_text}

Please answer this question:
{question}"""
        
        # Step 3: Send to assistant
        try:
            message = self.aoai_client.beta.threads.messages.create(
                thread_id=self.thread_id,
                role="user",
                content=user_message
            )
            
            # Step 4: Run the assistant
            run = self.aoai_client.beta.threads.runs.create(
                thread_id=self.thread_id,
                assistant_id=self.assistant_id,
            )
            
            # Wait for completion
            while run.status != "completed":
                if run.status == "failed":
                    return f"❌ Assistant run failed: {run.last_error}"
                
                time.sleep(0.5)
                run = self.aoai_client.beta.threads.runs.retrieve(
                    thread_id=self.thread_id,
                    run_id=run.id
                )
            
            # Step 5: Get response
            messages = self.aoai_client.beta.threads.messages.list(
                thread_id=self.thread_id
            )
            
            # Extract the latest assistant message
            response_text = None
            for msg in messages.data:
                if msg.role == "assistant":
                    response_text = msg.content[0].text
                    break
            
            if not response_text:
                return "❌ No response from assistant"
            
            # Step 6: Add citations
            if sources:
                citations = self._format_citations(sources)
                response_text = f"{response_text}\n\n{citations}"
            
            return response_text
        
        except Exception as e:
            return f"❌ Error: {str(e)}"
    
    def _build_context(self, docs: list) -> str:
        """Build context string from search results."""
        context_parts = []
        
        for i, doc in enumerate(docs, 1):
            content_preview = doc['content'][:500]
            if len(doc['content']) > 500:
                content_preview += "..."
            
            context_parts.append(
                f"Document {i}:\n"
                f"Title: {doc['title']}\n"
                f"Source: {doc['source_url']}\n"
                f"Content: {content_preview}"
            )
        
        return "\n\n".join(context_parts)
    
    def _format_citations(self, sources: list) -> str:
        """Format source citations."""
        citations = ["**Sources:**"]
        for source in sources:
            citations.append(f"📄 [{source['title']}]({source['url']})")
        return "\n".join(citations)
    
    def reset_conversation(self):
        """Start a new conversation thread."""
        self._create_thread()
        print("✅ Conversation reset - new thread created")


def main():
    """Interactive RAG assistant main loop."""
    print("\n" + "="*70)
    print("🤖 TechConnect6 - Assistants RAG Solution")
    print("="*70)
    print("Ask questions about your documentation.")
    print("Type 'reset' to start a new conversation, 'exit' to quit.\n")
    
    # Option 1: Use existing assistant ID (from .env or command line)
    assistant_id = None
    # Uncomment and set if you have a pre-configured assistant:
    # assistant_id = "asst_xxxxxxxxxxxxx"
    
    assistant = AssistantRAGSolution(assistant_id=assistant_id)
    
    print(f"\n🔗 Using Assistant: {assistant.assistant_id}")
    print(f"📌 Thread ID: {assistant.thread_id}\n")
    
    while True:
        try:
            question = input("Q: ").strip()
            
            if question.lower() in ['exit', 'quit', 'q']:
                print("\n👋 Goodbye!")
                break
            
            if question.lower() == 'reset':
                assistant.reset_conversation()
                print("✅ Ready for new conversation\n")
                continue
            
            if not question:
                continue
            
            print()
            answer = assistant.ask(question)
            print(f"\n{answer}\n")
        
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}\n")


if __name__ == "__main__":
    main()
