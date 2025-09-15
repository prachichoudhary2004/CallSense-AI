"""
CallSense AI - Advanced Customer Call Transcript Analysis
A Flask application that analyzes customer call transcripts using the Groq API
to generate summaries, sentiment analysis, and actionable insights.
"""

import os
import csv
import json
import requests
from flask import Flask, request, jsonify, render_template, send_from_directory
from flask_cors import CORS
import pandas as pd
from dotenv import load_dotenv
from datetime import datetime
import re

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)
CORS(app)

# Configuration
GROQ_API_KEY = os.getenv('GROQ_API_KEY')
GROQ_ENDPOINT = "https://api.groq.com/openai/v1/chat/completions"
CSV_FILE = "call_analysis.csv"

def call_groq_api(prompt, model="llama-3.1-8b-instant"):
    """
    Call the Groq API with the given prompt.
    
    Args:
        prompt (str): The prompt to send to Groq
        model (str): The model to use (default: llama-3.1-8b-instant)
    
    Returns:
        str: The response from Groq API
    """
    if not GROQ_API_KEY:
        # Mock mode - return simulated responses for demo purposes
        if "summarize" in prompt.lower():
            return "Customer experienced technical issues with payment processing and requested assistance with refund."
        elif "sentiment" in prompt.lower():
            if any(word in prompt.lower() for word in ['frustrated', 'angry', 'upset', 'problem', 'error', 'failed']):
                return "negative"
            elif any(word in prompt.lower() for word in ['happy', 'satisfied', 'great', 'excellent', 'thank']):
                return "positive"
            else:
                return "neutral"
    
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    
    # Updated data format for Groq API
    data = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "max_tokens": 150,
        "temperature": 0.1,
        "top_p": 1,
        "stream": False
    }
    
    try:
        response = requests.post(GROQ_ENDPOINT, headers=headers, json=data, timeout=30)
        
        # Print debug info for troubleshooting
        print(f"API Response Status: {response.status_code}")
        if response.status_code != 200:
            print(f"API Response Text: {response.text}")
        
        response.raise_for_status()
        
        result = response.json()
        return result['choices'][0]['message']['content'].strip()
    
    except requests.exceptions.RequestException as e:
        print(f"Request error details: {str(e)}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"Response status: {e.response.status_code}")
            print(f"Response text: {e.response.text}")
        raise Exception(f"Groq API request failed: {str(e)}")
    except KeyError as e:
        print(f"JSON parsing error: {str(e)}")
        print(f"Full response: {result}")
        raise Exception(f"Unexpected Groq API response format: {str(e)}")

def get_summary(transcript):
    """
    Get a 2-3 sentence summary of the transcript using Groq API.
    
    Args:
        transcript (str): The customer call transcript
    
    Returns:
        str: A 2-3 sentence summary
    """
    prompt = f"Summarize the following customer call transcript in 2–3 sentences. Be concise and use plain English. Transcript: {transcript}"
    return call_groq_api(prompt)

def get_sentiment(transcript):
    """
    Get the sentiment classification of the transcript using Groq API.
    
    Args:
        transcript (str): The customer call transcript
    
    Returns:
        str: One of 'positive', 'neutral', or 'negative'
    """
    prompt = f"Read the following transcript and classify the customer's sentiment as one of: positive, neutral, or negative. Return the single word only. Transcript: {transcript}"
    
    sentiment_raw = call_groq_api(prompt).lower().strip()
    
    # Normalize sentiment response
    if any(word in sentiment_raw for word in ['positive', 'good', 'happy', 'satisfied']):
        return 'positive'
    elif any(word in sentiment_raw for word in ['negative', 'bad', 'angry', 'frustrated', 'upset']):
        return 'negative'
    else:
        return 'neutral'

def save_to_csv(transcript, summary, sentiment):
    """
    Save the analysis results to CSV file.
    
    Args:
        transcript (str): Original transcript
        summary (str): Generated summary
        sentiment (str): Sentiment classification
    """
    # Create CSV file with headers if it doesn't exist
    if not os.path.exists(CSV_FILE):
        df = pd.DataFrame(columns=['Transcript', 'Summary', 'Sentiment'])
        df.to_csv(CSV_FILE, index=False, encoding='utf-8')
    
    # Append new row
    new_row = pd.DataFrame({
        'Transcript': [transcript],
        'Summary': [summary],
        'Sentiment': [sentiment]
    })
    
    # Read existing data and append
    try:
        existing_df = pd.read_csv(CSV_FILE, encoding='utf-8')
        updated_df = pd.concat([existing_df, new_row], ignore_index=True)
    except (FileNotFoundError, pd.errors.EmptyDataError):
        updated_df = new_row
    
    updated_df.to_csv(CSV_FILE, index=False, encoding='utf-8')

@app.route('/')
def index():
    """Serve the main HTML interface with modern frontend."""
    return render_template('index.html')

@app.route('/static/<path:filename>')
def static_files(filename):
    """Serve static files (CSS, JS, images)."""
    return send_from_directory('static', filename)

@app.route('/analyze', methods=['POST'])
def analyze_transcript():
    """
    Analyze a customer call transcript.
    
    Expects JSON: {"transcript": "text"}
    Returns JSON: {"transcript": "text", "summary": "text", "sentiment": "positive|neutral|negative"}
    """
    try:
        # Get transcript from request
        data = request.get_json()
        if not data or 'transcript' not in data:
            return jsonify({'error': 'Missing transcript in request'}), 400
        
        transcript = data['transcript'].strip()
        if not transcript:
            return jsonify({'error': 'Transcript cannot be empty'}), 400
        
        print(f"\n{'='*60}")
        print("PROCESSING NEW TRANSCRIPT")
        print(f"{'='*60}")
        print(f"Original Transcript:\n{transcript}")
        print(f"{'='*60}")
        
        # Get summary and sentiment from Groq API
        try:
            summary = get_summary(transcript)
            sentiment = get_sentiment(transcript)
        except Exception as e:
            print(f"Error calling Groq API: {str(e)}")
            return jsonify({'error': f'API error: {str(e)}'}), 500
        
        # Clean up responses
        summary = summary.replace('\n', ' ').strip()
        sentiment = sentiment.lower().strip()
        
        # Print results to console
        print(f"Generated Summary:\n{summary}")
        print(f"{'='*60}")
        print(f"Detected Sentiment: {sentiment}")
        print(f"{'='*60}")
        
        # Save to CSV
        try:
            save_to_csv(transcript, summary, sentiment)
            print(f"Results saved to {CSV_FILE}")
        except Exception as e:
            print(f"Error saving to CSV: {str(e)}")
            return jsonify({'error': f'CSV save error: {str(e)}'}), 500
        
        print(f"{'='*60}\n")
        
        # Return JSON response
        return jsonify({
            'transcript': transcript,
            'summary': summary,
            'sentiment': sentiment
        })
    
    except Exception as e:
        print(f"Unexpected error: {str(e)}")
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/api/history', methods=['GET'])
def get_analysis_history():
    """
    Get analysis history from CSV file.
    
    Returns JSON: {"history": [{"transcript": "text", "summary": "text", "sentiment": "text", "timestamp": "iso_date"}]}
    """
    try:
        if not os.path.exists(CSV_FILE):
            return jsonify({'history': []})
        
        df = pd.read_csv(CSV_FILE, encoding='utf-8')
        history = []
        
        for _, row in df.iterrows():
            history.append({
                'transcript': row['Transcript'],
                'summary': row['Summary'],
                'sentiment': row['Sentiment'],
                'timestamp': pd.Timestamp.now().isoformat()  # In a real app, you'd store actual timestamps
            })
        
        return jsonify({'history': history})
    
    except Exception as e:
        print(f"Error loading history: {str(e)}")
        return jsonify({'error': f'Failed to load history: {str(e)}'}), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """
    Get analysis statistics.
    
    Returns JSON: {"total": int, "positive": int, "neutral": int, "negative": int}
    """
    try:
        if not os.path.exists(CSV_FILE):
            return jsonify({'total': 0, 'positive': 0, 'neutral': 0, 'negative': 0})
        
        df = pd.read_csv(CSV_FILE, encoding='utf-8')
        sentiment_counts = df['Sentiment'].value_counts().to_dict()
        
        stats = {
            'total': len(df),
            'positive': sentiment_counts.get('positive', 0),
            'neutral': sentiment_counts.get('neutral', 0),
            'negative': sentiment_counts.get('negative', 0)
        }
        
        return jsonify(stats)
    
    except Exception as e:
        print(f"Error loading stats: {str(e)}")
        return jsonify({'error': f'Failed to load stats: {str(e)}'}), 500

@app.route('/api/export', methods=['GET'])
def export_data():
    """
    Export analysis data as CSV.
    
    Returns: CSV file download
    """
    try:
        if not os.path.exists(CSV_FILE):
            return jsonify({'error': 'No data to export'}), 404
        
        return send_from_directory('.', CSV_FILE, as_attachment=True, 
                                 download_name=f'call_analysis_export_{pd.Timestamp.now().strftime("%Y%m%d_%H%M%S")}.csv')
    
    except Exception as e:
        print(f"Error exporting data: {str(e)}")
        return jsonify({'error': f'Failed to export data: {str(e)}'}), 500

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    print("🚀 Starting CallAnalyzer Pro - Enhanced Edition...")
    print("=" * 60)
    
    if not GROQ_API_KEY:
        print("⚠️  WARNING: GROQ_API_KEY not found. Running in MOCK MODE.")
        print("   Set GROQ_API_KEY environment variable for full functionality.")
    else:
        print("✅ Groq API key detected. Running in FULL MODE.")
    
    print(f"📊 CSV file will be saved as: {CSV_FILE}")
    print("🌐 Server starting on http://127.0.0.1:5000")
    print("🎨 Modern UI available at http://127.0.0.1:5000")
    print("🔌 API endpoints:")
    print("   POST /analyze - Analyze transcript")
    print("   GET /api/history - Get analysis history")
    print("   GET /api/stats - Get statistics")
    print("   GET /api/export - Export data as CSV")
    print("=" * 60)
    
    # Ensure directories exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static/css', exist_ok=True)
    os.makedirs('static/js', exist_ok=True)
    
    app.run(debug=True, host='127.0.0.1', port=5000)
