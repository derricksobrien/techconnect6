import asyncio
import json
import os
import re
from datetime import datetime
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup
from src.config import TARGET_URLS, SCRAPER_TIMEOUT, SCRAPER_MAX_PAGES

class AzureAIScraper:
    """Async web scraper for documentation using Playwright and BeautifulSoup."""
    
    def __init__(self, output_dir="scraped_data"):
        self.output_dir = output_dir
        self.pages_scraped = 0
        self.max_pages = SCRAPER_MAX_PAGES
        
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def clean_text(self, text):
        """Removes extra whitespace and normalizes text."""
        text = re.sub(r'\s+', ' ', text)
        return text.strip()

    async def scrape_url(self, browser, url):
        """
        Navigates to a URL, waits for JavaScript to load, and extracts content.
        
        Args:
            browser: Playwright browser instance
            url: URL to scrape
            
        Returns:
            dict with scraped content or None if failed
        """
        page = await browser.new_page()
        print(f"[*] Scraping: {url}")
        
        try:
            # Navigate and wait for network idle (handles JS-heavy pages)
            await page.goto(url, wait_until="networkidle", timeout=SCRAPER_TIMEOUT)
            
            # Get rendered HTML
            content = await page.content()
            soup = BeautifulSoup(content, 'html.parser')

            # Remove boilerplate elements
            for element in soup(["script", "style", "nav", "footer", "header"]):
                element.decompose()

            # Extract title and content
            title = soup.title.string if soup.title else "No Title"
            main_content = soup.find('main') or soup.find('article') or soup.body
            text_content = self.clean_text(main_content.get_text(separator=' '))

            # Build result document
            result = {
                "source_url": url,
                "title": title.strip(),
                "timestamp": datetime.now().isoformat(),
                "content": text_content,
                "metadata": {
                    "char_count": len(text_content),
                    "word_count": len(text_content.split())
                }
            }

            # Save JSON for Azure indexing
            filename = re.sub(r'\W+', '_', url.split('//')[-1]) + ".json"
            filepath = os.path.join(self.output_dir, filename)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(result, f, indent=4, ensure_ascii=False)
            
            self.pages_scraped += 1
            print(f"[+] Saved: {filename}")
            return result

        except Exception as e:
            print(f"[!] Error scraping {url}: {str(e)}")
            return None
        finally:
            await page.close()

    async def run(self):
        """Main scraper loop using async browser."""
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            
            # Limit URLs to max_pages
            urls_to_scrape = TARGET_URLS[:self.max_pages]
            
            tasks = [self.scrape_url(browser, url) for url in urls_to_scrape]
            results = await asyncio.gather(*tasks)
            
            await browser.close()
            return results

if __name__ == "__main__":
    print("\n" + "="*60)
    print("TechConnect6 - Documentation Web Scraper")
    print("="*60 + "\n")
    
    scraper = AzureAIScraper()
    
    try:
        print(f"Scraping {len(TARGET_URLS)} URLs...\n")
        results = asyncio.run(scraper.run())
        
        successful = len([r for r in results if r is not None])
        print(f"\n" + "="*60)
        print(f"[+] Scraping Complete")
        print(f"   Pages scraped: {successful}")
        print(f"   Output directory: {scraper.output_dir}/")
        print("="*60 + "\n")
        
    except Exception as e:
        print(f"\n[!] Fatal error: {str(e)}")
        import traceback
        traceback.print_exc()
