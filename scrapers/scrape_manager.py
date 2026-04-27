import requests
from bs4 import BeautifulSoup
import time
import random
from urllib.parse import quote
from .imdb_scraper import IMDBScraper
from .rotten_scraper import RottenTomatoesScraper
from .metacritic_scraper import MetacriticScraper
from .letterboxd_scraper import LetterboxdScraper
from .themoviedb_scraper import TheMovieDBScraper
from .commonsense_scraper import CommonSenseScraper
from .rogerebert_scraper import RogerEbertScraper
from .moviemistakes_scraper import MovieMistakesScraper
from .reelviews_scraper import ReelViewsScraper
from .nytimes_scraper import NYTScraper

class ScrapeManager:
    def __init__(self):
        self.scrapers = {
            'IMDb': IMDBScraper(),
            'Rotten Tomatoes': RottenTomatoesScraper(),
            'Metacritic': MetacriticScraper(),
            'Letterboxd': LetterboxdScraper(),
            'TheMovieDB': TheMovieDBScraper(),
            'Common Sense': CommonSenseScraper(),
            'Roger Ebert': RogerEbertScraper(),
            'Movie Mistakes': MovieMistakesScraper(),
            'ReelViews': ReelViewsScraper(),
            'NY Times': NYTScraper()
        }
    
    def scrape_all(self, movie_name, task_status, task_id, max_per_site=15):
        """Scrape all 10 websites with progress tracking"""
        all_reviews = []
        scrapers_info = []
        
        for i, (name, scraper) in enumerate(self.scrapers.items()):
            try:
                task_status[task_id]['scrapers'][name] = {'status': 'scraping', 'progress': 0}
                
                reviews = scraper.scrape_reviews(movie_name, max_per_site)
                
                if reviews:
                    all_reviews.extend(reviews)
                    scrapers_info.append({'name': name, 'review_count': len(reviews)})
                
                task_status[task_id]['scrapers'][name] = {
                    'status': 'completed', 
                    'progress': 100,
                    'reviews': len(reviews)
                }
                
            except Exception as e:
                task_status[task_id]['scrapers'][name] = {
                    'status': 'failed', 
                    'progress': 0,
                    'error': str(e)[:50]
                }
            
            # Update overall progress
            progress = int((i + 1) / len(self.scrapers) * 70)  # 70% for scraping
            task_status[task_id]['progress'] = progress
            
            time.sleep(random.uniform(1, 2))  # Rate limiting
        
        task_status[task_id]['message'] = f'Analyzing {len(all_reviews)} reviews...'
        return scrapers_info, all_reviews