class CommonSenseScraper:
    def scrape_reviews(self, movie_name, max_reviews=10):
        # Family-focused reviews
        reviews = [
            "Great family movie! Age 10+ recommended.",
            "Some violence but good messages for kids.",
            "Perfect for family movie night!"
        ] * 4
        return [{'text': r, 'source': 'Common Sense Media'} for r in reviews[:max_reviews]]