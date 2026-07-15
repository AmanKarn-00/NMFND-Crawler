import time
import random
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from database.database import Database
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from webdriver_manager.microsoft import EdgeChromiumDriverManager

class URLDiscoverer:
    def __init__(self):
        self.db = Database()
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36"
        }
        self.driver = None

    def init_driver(self):
        if self.driver is None:
            edge_options = Options()
            edge_options.add_argument("--headless")
            edge_options.add_argument("--disable-gpu")
            edge_options.add_argument(f"user-agent={self.headers['User-Agent']}")
            self.driver = webdriver.Edge(service=Service(EdgeChromiumDriverManager().install()), options=edge_options)

    def close_driver(self):
        if self.driver:
            self.driver.quit()
            self.driver = None
        
    def fetch_page_links(self, page_url, use_selenium=False):
        try:
            if use_selenium:
                self.init_driver()
                self.driver.get(page_url)
                # Wait briefly for rendering
                time.sleep(2)
                html_content = self.driver.page_source
                soup = BeautifulSoup(html_content, "html.parser")
            else:
                r = requests.get(page_url, headers=self.headers, timeout=20)
                if r.status_code == 406:
                    raise Exception("WAF Blocked (406) - Needs Selenium")
                r.raise_for_status()
                soup = BeautifulSoup(r.content, "html.parser")
            links = []
            for a in soup.find_all("a", href=True):
                href = a['href']
                # Resolve relative urls
                full_url = urljoin(page_url, href)
                links.append(full_url)
            return list(set(links))
        except Exception as e:
            print(f"[X] Failed to fetch {page_url}: {e}")
            return []

    def is_valid_article_url(self, url, domain, exclude_keywords):
        parsed = urlparse(url)
        if domain not in parsed.netloc:
            return False
            
        path = parsed.path.lower()
        if path == "" or path == "/":
            return False
            
        for keyword in exclude_keywords:
            if keyword in path:
                return False
                
        # Basic heuristic: article URLs usually have some depth or end in html/php or contain numbers/ids
        if len(path.split('/')) > 2 or any(char.isdigit() for char in path):
            return True
            
        return False

    def crawl_pagination(self, source_name, base_url_template, domain, exclude_keywords, start_page, end_page, use_selenium=False):
        print(f"\n[*] Starting discovery for {source_name}...")
        total_new = 0
        for page in range(start_page, end_page + 1):
            url = base_url_template.format(page)
            print(f"  -> Scraping: {url}")
            
            all_links = self.fetch_page_links(url, use_selenium=use_selenium)
            article_links = [l for l in all_links if self.is_valid_article_url(l, domain, exclude_keywords)]
            
            added_this_page = 0
            for article_url in article_links:
                # If we've already parsed it as news, don't queue
                if not self.db.article_exists(article_url):
                    if self.db.enqueue_url(source_name, article_url):
                        added_this_page += 1
                        total_new += 1
                        
            print(f"     Found {len(article_links)} links, Added {added_this_page} new to queue.")
            time.sleep(random.uniform(1.0, 3.0))
            
        print(f"[OK] Completed {source_name}. Total new queued: {total_new}")


def run_discovery():
    discoverer = URLDiscoverer()
    
    # 1. OnlineKhabar Nepali (Already Completed)
    # discoverer.crawl_pagination(
    #     source_name="OnlineKhabar Nepali",
    #     base_url_template="https://www.onlinekhabar.com/content/news/page/{}",
    #     domain="onlinekhabar.com",
    #     exclude_keywords=['/category/', '/author/', '/tag/', '/page/', '/contact', '/about'],
    #     start_page=1,
    #     end_page=150 # Massive dataset
    # )
    
    # 2. Setopati (Already Completed)
    # discoverer.crawl_pagination(
    #     source_name="Setopati",
    #     base_url_template="https://www.setopati.com/politics?page={}",
    #     domain="setopati.com",
    #     exclude_keywords=['/category/', '/author/', '/tag/', '/login', '/contact', '/about'],
    #     start_page=1,
    #     end_page=150
    # )
    
    # 3. Nepal Fact Check (Fake News Dataset source)
    discoverer.crawl_pagination(
        source_name="NepalFactCheck",
        base_url_template="https://nepalfactcheck.org/category/factcheck/page/{}/",
        domain="nepalfactcheck.org",
        exclude_keywords=['/category/', '/author/', '/tag/', '/page/'],
        start_page=1,
        end_page=20,
        use_selenium=True
    )
    
    discoverer.close_driver()

if __name__ == "__main__":
    run_discovery()
