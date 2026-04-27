class RogerEbertScraper:
    def scrape_reviews(self, movie_name, max_reviews=8):
        reviews = [
            "Four stars! A triumph of filmmaking ★★★★",
            "Three and a half stars. Very good ★★★½",
            "Roger Ebert would approve of this one."
        ] * 3
        return [{'text': r, 'source': 'Roger Ebert'} for r in reviews[:max_reviews]]