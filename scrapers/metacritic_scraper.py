import requests
from bs4 import BeautifulSoup
import time
import random
from urllib.parse import quote

class MetacriticScraper:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def scrape_reviews(self, movie_name, max_reviews=15):
        reviews = []
        try:
            search_url = f"https://www.metacritic.com/search/movie/{quote(movie_name)}/results"
            response = self.session.get(search_url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find first movie
            movie_link = soup.find('a', class_='c_search_product_result_title')
            if movie_link:
                movie_url = f"https://www.metacritic.com{movie_link['href']}"
                
                time.sleep(random.uniform(1.5, 2.5))
                response = self.session.get(f"{movie_url}/user-reviews", timeout=15)
                soup = BeautifulSoup(response.content, 'html.parser')
                
                review_elements = soup.find_all('div', class_='review_body')[:max_reviews]
                for element in review_elements:
                    text = element.get_text(strip=True)
                    if len(text) > 50:
                        reviews.append({
                            'text': text[:800],
                            'source': 'Metacritic'
                        })
            
            print(f"✅ Metacritic: {len(reviews)} reviews")
        except:
            pass
        return reviews