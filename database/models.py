from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class AnalysisHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    movie_name = db.Column(db.String(200), nullable=False)
    total_reviews = db.Column(db.Integer, default=0)
    overall_sentiment = db.Column(db.Float, default=0.0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Analysis {self.movie_name}: {self.total_reviews} reviews>'

class SystemStats(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    total_movies = db.Column(db.Integer, default=0)
    total_reviews = db.Column(db.Integer, default=0)
    success_rate = db.Column(db.Float, default=0.0)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)