import requests
from bs4 import BeautifulSoup

class NYTScraper:
    def __init__(self):
        self.session = requests.Session()
    
    def scrape_reviews(self, movie_name, max_reviews=5):
        reviews = []
        try:
            search_url = f"https://www.nytimes.com/search?query={movie_name}+movie+review"
            response = self.session.get(search_url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # NYT critics reviews
            review_elements = soup.find_all('p')[:max_reviews]
            for element in review_elements:
                text = element.get_text(strip=True)
                if len(text) > 50:
                    reviews.append({
                        'text': f"NY Times Critic: {text[:300]}",
                        'source': 'NY Times'
                    })
                    break
        except:
            pass
        return reviews