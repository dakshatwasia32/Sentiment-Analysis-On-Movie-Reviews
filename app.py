from flask import Flask, render_template, request, jsonify, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os
import json
from datetime import datetime
import threading
import time
from sqlalchemy import func

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-2024'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///movie_analysis.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# ✅ FIXED: Initialize SQLAlchemy
from database.models import db
db.init_app(app)

# Import AFTER db init
from scrapers.scrape_manager import ScrapeManager
from ml.models.sentiment_model import SentimentAnalyzer
from database.models import AnalysisHistory, SystemStats

# Initialize
scrape_manager = ScrapeManager()
sentiment_analyzer = SentimentAnalyzer()
task_status = {}
analysis_results = {}

@app.route('/')
def home():
    recent_movies = AnalysisHistory.query.order_by(AnalysisHistory.id.desc()).limit(5).all()
    suggestions = ['Oppenheimer', 'Barbie', 'Dune Part Two', 'Stree 2', 'Jawan']
    return render_template('home.html', recent=recent_movies, suggestions=suggestions)

@app.route('/analyze', methods=['POST'])
def analyze_movie():
    movie_name = request.json.get('movie_name', '').strip()
    if not movie_name:
        return jsonify({'error': 'Please enter movie name'}), 400
    
    task_id = f"{movie_name}_{int(time.time())}"
    task_status[task_id] = {'status': 'processing', 'progress': 0, 'scrapers': {}}
    
    thread = threading.Thread(target=process_analysis, args=(movie_name, task_id))
    thread.start()
    
    return jsonify({'task_id': task_id})

@app.route('/status/<task_id>')
def status(task_id):
    return jsonify(task_status.get(task_id, {
        'status': 'processing',
        'progress': 0,
        'message': 'Initializing...'
    }))

@app.route('/results/<task_id>')
def results(task_id):
    if task_id in analysis_results:
        return render_template('results.html', data=analysis_results[task_id], task_id=task_id)
    return redirect(url_for('home'))

@app.route('/detailed/<task_id>')
def detailed(task_id):
    if task_id in analysis_results:
        return render_template('detailed.html', data=analysis_results[task_id], task_id=task_id)
    return redirect(url_for('home'))

@app.route('/stats')
def stats_dashboard():
    total_movies = AnalysisHistory.query.count()
    total_reviews = db.session.query(func.sum(AnalysisHistory.total_reviews)).scalar() or 0
    return render_template('stats.html', stats={
        'total_movies': total_movies,
        'total_reviews': total_reviews
    })

@app.route('/models')
def model_tuning():
    return render_template('models.html')

@app.route('/results/demo')
def demo_results():
    """Demo results page"""
    demo_data = {
        'movie_name': 'Oppenheimer',
        'total_reviews': 245,
        'overall_percentages': {
            'Excellent': 42, 'Good': 28, 'Average': 15, 
            'Neutral': 8, 'Bad': 5, 'Terrible': 2
        },
        'website_stats': {
            'IMDb': {'count': 85, 'percentages': {'Excellent': 45, 'Good': 25, 'Average': 15, 'Neutral': 10, 'Bad': 4, 'Terrible': 1}},
            'Rotten Tomatoes': {'count': 65, 'percentages': {'Excellent': 40, 'Good': 30, 'Average': 18, 'Neutral': 7, 'Bad': 4, 'Terrible': 1}},
            'Letterboxd': {'count': 45, 'percentages': {'Excellent': 50, 'Good': 20, 'Average': 15, 'Neutral': 10, 'Bad': 4, 'Terrible': 1}},
            # Add more demo websites...
        },
        'sample_reviews': [
            {'text': 'Masterpiece of cinema! Nolan at his best.', 'source': 'IMDb', 'sentiment': 'Excellent'},
            {'text': 'Visually stunning but predictable plot.', 'source': 'Rotten Tomatoes', 'sentiment': 'Average'},
            {'text': '5 stars! Best film of 2023.', 'source': 'Letterboxd', 'sentiment': 'Excellent'}
        ]
    }
    return render_template('results.html', data=demo_data, task_id='demo')

def process_analysis(movie_name, task_id):
    with app.app_context():
        try:
            # Scraping
            scrapers_info, all_reviews = scrape_manager.scrape_all(
                movie_name, task_status, task_id
            )

            if not all_reviews:
                task_status[task_id]['status'] = 'error'
                task_status[task_id]['message'] = 'No reviews found'
                return

            # Analyze sentiments
            processed_reviews = []
            for review in all_reviews:
                sentiment = sentiment_analyzer.predict(review['text'])
                processed_reviews.append({
                    **review,
                    'sentiment': sentiment
                })

            # Calculate stats
            results = calculate_stats(
                processed_reviews, scrapers_info, movie_name
            )

            # Save to DB
            history = AnalysisHistory(
                movie_name=movie_name,
                total_reviews=len(processed_reviews),
                overall_sentiment=results['overall_percentages'].get('Excellent', 0)
            )
            db.session.add(history)
            db.session.commit()

            # Store results
            analysis_results[task_id] = results

            # Mark complete
            task_status[task_id]['status'] = 'completed'
            task_status[task_id]['message'] = 'Completed successfully'

        except Exception as e:
            task_status[task_id]['status'] = 'error'
            task_status[task_id]['message'] = str(e)

def calculate_stats(reviews, scrapers_info, movie_name):
    sentiments = ['Excellent', 'Good', 'Average', 'Neutral', 'Bad', 'Terrible']
    
    counts = {s: 0 for s in sentiments}
    for review in reviews:
        counts[review['sentiment']] += 1
    
    total = len(reviews)
    overall = {s: round(c/total*100, 1) if total > 0 else 0 for s, c in counts.items()}
    
    website_stats = {}
    for info in scrapers_info:
        site_reviews = [r for r in reviews if r.get('source', '') == info['name']]
        site_counts = {s: 0 for s in sentiments}
        for r in site_reviews:
            site_counts[r['sentiment']] += 1
        website_stats[info['name']] = {
            'count': len(site_reviews),
            'percentages': {s: round(c/len(site_reviews)*100, 1) if site_reviews else 0 for s, c in site_counts.items()}
        }
    
    return {
        'movie_name': movie_name,
        'total_reviews': total,
        'overall_percentages': overall,
        'website_stats': website_stats,
        'sample_reviews': reviews[:10]
    }


if __name__ == '__main__':
    # ✅ FIXED: Create tables properly for Flask 2.3+
    with app.app_context():
        db.create_all()
        print("✅ Database tables created!")
        print("🧠 Loading ML model...")
    
    print("🚀 Server starting on http://127.0.0.1:5000")
    app.run(debug=True, port=5000, use_reloader=True)