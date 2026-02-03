"""
GitHub & Microsoft Docs Scraper for POC Knowledge Base

Fetches repositories and architecture guides related to specific solution areas
and indexes them for RAG-powered POC generation.
"""

import asyncio
import json
import logging
from typing import List, Dict, Optional
from dataclasses import dataclass, asdict
from datetime import datetime
import aiohttp
from urllib.parse import urljoin

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class DocumentSource:
    """Represents a document source for indexing."""
    id: str
    title: str
    content: str
    source_url: str
    source_type: str  # "github", "microsoft_docs", "architecture_guide"
    solution_area: str
    metadata: Dict


class GitHubRepositoryScraper:
    """Scrapes GitHub repositories for code examples and documentation."""
    
    def __init__(self, github_token: Optional[str] = None):
        """
        Initialize GitHub scraper.
        
        Args:
            github_token: Optional GitHub API token for higher rate limits
        """
        self.github_token = github_token
        self.base_url = "https://api.github.com"
        self.headers = {
            "Accept": "application/vnd.github.v3+json",
            "Authorization": f"token {github_token}" if github_token else ""
        }
    
    async def search_repositories(self, query: str, language: str = "python", 
                                 max_results: int = 5) -> List[Dict]:
        """
        Search GitHub repositories.
        
        Args:
            query: Search query (keywords)
            language: Programming language filter
            max_results: Maximum number of results
            
        Returns:
            List of repository metadata
        """
        search_url = f"{self.base_url}/search/repositories"
        params = {
            "q": f"{query} language:{language} stars:>10",
            "sort": "stars",
            "order": "desc",
            "per_page": max_results
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.get(search_url, params=params, headers=self.headers) as resp:
                if resp.status == 200:
                    data = await resp.json()
                    logger.info(f"Found {len(data['items'])} repositories for '{query}'")
                    return data['items']
                else:
                    logger.error(f"GitHub API error: {resp.status}")
                    return []
    
    async def get_repository_readme(self, owner: str, repo: str) -> Optional[str]:
        """
        Fetch README content from a repository.
        
        Args:
            owner: Repository owner
            repo: Repository name
            
        Returns:
            README content or None
        """
        readme_url = f"{self.base_url}/repos/{owner}/{repo}/readme"
        headers = {**self.headers, "Accept": "application/vnd.github.v3.raw"}
        
        async with aiohttp.ClientSession() as session:
            async with session.get(readme_url, headers=headers) as resp:
                if resp.status == 200:
                    return await resp.text()
                else:
                    logger.debug(f"No README found for {owner}/{repo}")
                    return None


class MicrosoftDocsScraperFetcher:
    """Fetches Microsoft Learn documentation for solution areas."""
    
    def __init__(self):
        """Initialize Microsoft Docs fetcher."""
        self.base_url = "https://learn.microsoft.com"
        self.session = None
    
    async def fetch_documentation(self, doc_url: str) -> Optional[str]:
        """
        Fetch documentation from a URL.
        
        Args:
            doc_url: URL to fetch
            
        Returns:
            Page content or None
        """
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(doc_url, timeout=aiohttp.ClientTimeout(total=10)) as resp:
                    if resp.status == 200:
                        return await resp.text()
        except asyncio.TimeoutError:
            logger.warning(f"Timeout fetching {doc_url}")
        except Exception as e:
            logger.error(f"Error fetching {doc_url}: {e}")
        
        return None
    
    def extract_learning_path_summary(self, html_content: str, doc_url: str) -> str:
        """
        Extract key information from Microsoft Learn documentation.
        
        Args:
            html_content: HTML content of the page
            doc_url: URL for reference
            
        Returns:
            Extracted summary text
        """
        # Simple extraction - in production, use BeautifulSoup
        try:
            import re
            # Extract title
            title_match = re.search(r'<title>([^<]+)</title>', html_content)
            title = title_match.group(1) if title_match else "Unknown"
            
            # Extract main content (simplified)
            content_match = re.search(r'<main[^>]*>(.*?)</main>', html_content, re.DOTALL)
            content = content_match.group(1) if content_match else html_content[:1000]
            
            # Clean HTML tags
            content = re.sub(r'<[^>]+>', '\n', content)
            content = re.sub(r'\n\s*\n', '\n', content)
            
            return f"Title: {title}\n\nContent:\n{content[:2000]}..."
        except Exception as e:
            logger.error(f"Error extracting content: {e}")
            return ""


class KnowledgeBaseBuilder:
    """Builds a knowledge base from various sources for POC generation."""
    
    def __init__(self):
        """Initialize knowledge base builder."""
        self.github_scraper = GitHubRepositoryScraper()
        self.docs_fetcher = MicrosoftDocsScraperFetcher()
        self.sources: List[DocumentSource] = []
    
    async def collect_sources_for_area(self, solution_area: str, 
                                       github_keywords: List[str],
                                       microsoft_docs: List[str],
                                       max_repos: int = 3) -> List[DocumentSource]:
        """
        Collect document sources for a solution area.
        
        Args:
            solution_area: Solution area key
            github_keywords: Keywords to search on GitHub
            microsoft_docs: Microsoft documentation URLs
            max_repos: Maximum repositories to fetch
            
        Returns:
            List of collected document sources
        """
        sources = []
        
        logger.info(f"\n📚 Collecting sources for {solution_area}...")
        
        # Fetch GitHub repositories
        for keyword in github_keywords[:2]:  # Limit to first 2 keywords
            logger.info(f"  🔍 Searching GitHub for '{keyword}'...")
            repos = await self.github_scraper.search_repositories(keyword, max_results=max_repos)
            
            for repo in repos:
                readme = await self.github_scraper.get_repository_readme(
                    repo['owner']['login'], repo['name']
                )
                
                if readme:
                    source = DocumentSource(
                        id=f"github-{repo['id']}",
                        title=repo['full_name'],
                        content=readme[:3000],  # Limit content size
                        source_url=repo['html_url'],
                        source_type="github",
                        solution_area=solution_area,
                        metadata={
                            "stars": repo['stargazers_count'],
                            "language": repo['language'],
                            "topics": repo.get('topics', [])
                        }
                    )
                    sources.append(source)
                    logger.info(f"    ✅ Added {repo['full_name']}")
        
        # Fetch Microsoft documentation
        logger.info(f"  📖 Fetching Microsoft documentation...")
        for doc_url in microsoft_docs[:2]:  # Limit to first 2 docs
            content = await self.docs_fetcher.fetch_documentation(doc_url)
            if content:
                summary = self.docs_fetcher.extract_learning_path_summary(content, doc_url)
                source = DocumentSource(
                    id=f"msdocs-{hash(doc_url) % 10000}",
                    title=f"Microsoft Learn: {solution_area}",
                    content=summary,
                    source_url=doc_url,
                    source_type="microsoft_docs",
                    solution_area=solution_area,
                    metadata={"doc_type": "learning_path"}
                )
                sources.append(source)
                logger.info(f"    ✅ Added {doc_url}")
        
        self.sources.extend(sources)
        logger.info(f"  Total sources collected: {len(sources)}")
        return sources
    
    def save_knowledge_base(self, filepath: str) -> None:
        """Save knowledge base to file."""
        data = {
            "timestamp": datetime.now().isoformat(),
            "total_sources": len(self.sources),
            "sources": [asdict(source) for source in self.sources]
        }
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        logger.info(f"✅ Knowledge base saved to {filepath}")
    
    def load_knowledge_base(self, filepath: str) -> None:
        """Load knowledge base from file."""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            self.sources = [
                DocumentSource(**source) for source in data['sources']
            ]
            logger.info(f"✅ Loaded {len(self.sources)} sources from {filepath}")
        except FileNotFoundError:
            logger.warning(f"Knowledge base file not found: {filepath}")


async def main():
    """Example usage."""
    from src.solution_areas import SOLUTION_AREAS
    
    builder = KnowledgeBaseBuilder()
    
    # Collect sources for one area as example
    area = SOLUTION_AREAS['ai_ml']
    sources = await builder.collect_sources_for_area(
        'ai_ml',
        area['github_keywords'],
        area['microsoft_docs'],
        max_repos=2
    )
    
    # Save knowledge base
    builder.save_knowledge_base("knowledge_base.json")
    
    print(f"\n✅ Collected {len(sources)} sources")


if __name__ == "__main__":
    asyncio.run(main())
