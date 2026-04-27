import requests
import time

class TheMovieDBScraper:
    def __init__(self):
        self.api_key = "3fd2be6f0c70a2a598f084ddfb75487c"  # Public demo key
        self.base_url = "https://api.themoviedb.org/3"
    
    def scrape_reviews(self, movie_name, max_reviews=15):
        reviews = []
        try:
            # Search movie
            search_url = f"{self.base_url}/search/movie"
            params = {
                'api_key': self.api_key,
                'query': movie_name,
                'language': 'en-US'
            }
            
            response = requests.get(search_url, params=params, timeout=10)
            data = response.json()
            
            if data['results']:
                movie_id = data['results'][0]['id']
                # Get reviews
                reviews_url = f"{self.base_url}/movie/{movie_id}/reviews"
                params['language'] = 'en-US'
                
                time.sleep(1)
                response = requests.get(reviews_url, params=params)
                review_data = response.json()
                
                for review in review_data['results'][:max_reviews]:
                    reviews.append({
                        'text': review['content'][:800],
                        'source': 'TheMovieDB'
                    })
            
            print(f"✅ TMDb: {len(reviews)} reviews")
        except:
            pass
        return reviews