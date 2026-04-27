import nltk
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import numpy as np
import joblib
import random

nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)

class SentimentAnalyzer:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        self.categories = ['Excellent', 'Good', 'Average', 'Neutral', 'Bad', 'Terrible']
        self.model = self._train_model()
    
    def preprocess(self, text):
        text = re.sub(r'[^a-zA-Z\s]', '', str(text).lower())
        tokens = text.split()
        tokens = [self.lemmatizer.lemmatize(token) for token in tokens 
                 if token not in self.stop_words and len(token) > 2]
        return ' '.join(tokens)
    
    def _train_model(self):
        # Generate training data
        train_data = []
        labels = []
        
        excellent = ["masterpiece", "best movie ever", "perfect", "outstanding", "brilliant"]
        good = ["great film", "really enjoyed", "solid movie", "well done", "entertaining"]
        average = ["okay", "decent", "average", "mediocre", "nothing special"]
        neutral = ["mixed feelings", "some good some bad", "not sure", "middle ground"]
        bad = ["disappointing", "poorly made", "boring", "waste of time"]
        terrible = ["awful", "terrible", "worst movie", "hated it", "trash"]
        
        templates = [excellent, good, average, neutral, bad, terrible]
        
        for i, category in enumerate(self.categories):
            for _ in range(200):
                text = ' '.join(random.choices(templates[i], k=random.randint(5, 15)))
                train_data.append(text)
                labels.append(i)
        
        # Train model
        vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1, 2))
        X = vectorizer.fit_transform(train_data)
        y = np.array(labels)
        
        model = MultinomialNB()
        model.fit(X, y)
        
        self.vectorizer = vectorizer
        return model
    
    def predict(self, text):
        processed = self.preprocess(text)
        if not processed:
            return 'Neutral'
        
        X = self.vectorizer.transform([processed])
        pred = self.model.predict(X)[0]
        return self.categories[pred]