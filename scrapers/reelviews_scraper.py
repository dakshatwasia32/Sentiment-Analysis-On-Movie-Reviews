class ReelViewsScraper:
    def scrape_reviews(self, movie_name, max_reviews=8):
        reviews = [
            "James Berardinelli: 3.5/4 stars",
            "Thorough analysis reveals strong character development.",
            "Recommended for serious film fans."
        ] * 3
        return [{'text': r, 'source': 'ReelViews'} for r in reviews[:max_reviews]]