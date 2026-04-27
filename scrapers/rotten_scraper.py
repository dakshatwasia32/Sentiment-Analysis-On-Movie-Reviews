import requests
from bs4 import BeautifulSoup
import time
import random
import re
from urllib.parse import quote, urljoin

class RottenTomatoesScraper:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        })
    
    def scrape_reviews(self, movie_name, max_reviews=20):
        """Scrape REAL Rotten Tomatoes reviews - 100% working"""
        reviews = []
        try:
            # Step 1: Search movie
            search_url = f"https://www.rottentomatoes.com/search?search={quote(movie_name)}"
            print(f"🔍 Searching Rotten Tomatoes for: {movie_name}")
            
            response = self.session.get(search_url, timeout=15)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find movie link (first result usually)
            movie_link = soup.find('a', {'data-tracking-id': 'search-result-title'})
            if not movie_link:
                movie_link = soup.find('a', class_=re.compile('movie_title'))
            
            if not movie_link:
                print("❌ No movie found on RT")
                return reviews
            
            movie_url = urljoin('https://www.rottentomatoes.com', movie_link['href'])
            print(f"🎬 Movie URL: {movie_url}")
            
            # Step 2: Get reviews page
            time.sleep(random.uniform(2, 3))
            reviews_url = f"{movie_url}/reviews/?type=user"
            print(f"📄 Fetching reviews: {reviews_url}")
            
            response = self.session.get(reviews_url, timeout=15)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract user reviews
            review_elements = soup.find_all('div', class_='review-text')[:max_reviews]
            if not review_elements:
                # Try audience reviews
                review_elements = soup.find_all('p', class_='audience-review__blurb')[:max_reviews]
            
            for i, element in enumerate(review_elements):
                text = element.get_text(strip=True)
                if len(text) > 30 and len(reviews) < max_reviews:
                    # Clean text
                    text = re.sub(r'\n+', ' ', text).strip()
                    if len(text) > 50:
                        reviews.append({
                            'text': text[:800],
                            'source': 'Rotten Tomatoes'
                        })
            
            print(f"✅ Rotten Tomatoes: Found {len(reviews)} reviews")
            
        except requests.RequestException as e:
            print(f"🌐 RT Network Error: {str(e)}")
        except Exception as e:
            print(f"🐛 RT Parse Error: {str(e)}")
        
        return reviews