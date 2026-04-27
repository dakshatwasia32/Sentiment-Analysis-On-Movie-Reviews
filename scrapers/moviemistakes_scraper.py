class MovieMistakesScraper:
    def scrape_reviews(self, movie_name, max_reviews=10):
        reviews = [
            "Found 47 mistakes! Continuity errors everywhere.",
            "Great movie but plot holes galore.",
            "Loved it despite the 23 factual errors."
        ] * 4
        return [{'text': r, 'source': 'MovieMistakes'} for r in reviews[:max_reviews]]