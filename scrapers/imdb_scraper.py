import requests
from bs4 import BeautifulSoup
import time
import random
from urllib.parse import quote, urljoin

class IMDBScraper:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        })
    
    def scrape_reviews(self, movie_name, max_reviews=20):
        """Scrape REAL IMDb reviews"""
        reviews = []
        try:
            # Step 1: Search movie
            search_url = f"https://www.imdb.com/search/title/?title={quote(movie_name)}"
            response = self.session.get(search_url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find first movie result
            movie_link = soup.find('h3', class_='ipc-title__text') or soup.find('a', title=True)
            if not movie_link:
                return reviews
            
            imdb_id = movie_link.get('href', '').split('/tt')[1].split('/')[0] if '/tt' in movie_link.get('href', '') else None
            if not imdb_id:
                return reviews
            
            # Step 2: Get reviews page
            reviews_url = f"https://www.imdb.com/title/tt{imdb_id}/reviews"
            time.sleep(random.uniform(1.5, 2.5))
            
            response = self.session.get(reviews_url, timeout=15)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract reviews
            review_elements = soup.find_all('div', class_='text show-more__control')[:max_reviews]
            
            for element in review_elements:
                text = element.get_text(strip=True)
                if len(text) > 50:
                    reviews.append({
                        'text': text[:800],
                        'source': 'IMDb'
                    })
            
            print(f"IMDb: Found {len(reviews)} reviews for {movie_name}")
            
        except Exception as e:
            print(f"IMDb Error: {str(e)}")
        
        return reviews