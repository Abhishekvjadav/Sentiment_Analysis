from flask import Flask, request, jsonify, render_template
import pickle
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)

# Load model
model_path = 'sentiment_model.pkl'
if not os.path.exists(model_path):
    print(f"ERROR: Model not found at {model_path}")
    print("Please run 'python train_model.py' first to train the model.")
    exit(1)

with open(model_path, 'rb') as f:
    model = pickle.load(f)

print("✓ Model loaded successfully")

# Init DB
def init_db():
    conn = sqlite3.connect('feedback.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS feedbacks
                 (id INTEGER PRIMARY KEY, text TEXT, sentiment TEXT, timestamp TEXT)''')
    conn.commit()
    conn.close()
    print("✓ Database initialized")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        text = data.get('text', '').strip()
        
        if not text:
            return jsonify({'error': 'Empty text'}), 400
        
        # Predict
        sentiment = model.predict([text])[0]
        confidence = float(max(model.predict_proba([text])[0]))
        
        # Save to DB
        conn = sqlite3.connect('feedback.db')
        c = conn.cursor()
        c.execute("INSERT INTO feedbacks (text, sentiment, timestamp) VALUES (?, ?, ?)",
                  (text, sentiment, datetime.now().isoformat()))
        conn.commit()
        conn.close()
        
        return jsonify({
            'sentiment': sentiment,
            'confidence': round(confidence, 2)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/stats')
def stats():
    try:
        conn = sqlite3.connect('feedback.db')
        c = conn.cursor()
        c.execute("SELECT sentiment, COUNT(*) FROM feedbacks GROUP BY sentiment")
        rows = c.fetchall()
        conn.close()
        
        data = {row[0]: row[1] for row in rows}
        # Ensure all sentiments are present
        for sentiment in ['positive', 'negative', 'neutral']:
            if sentiment not in data:
                data[sentiment] = 0
        
        return jsonify(data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/history')
def history():
    try:
        conn = sqlite3.connect('feedback.db')
        c = conn.cursor()
        c.execute("SELECT text, sentiment, timestamp FROM feedbacks ORDER BY id DESC LIMIT 50")
        rows = c.fetchall()
        conn.close()
        
        result = [{'text': r[0], 'sentiment': r[1], 'timestamp': r[2]} for r in rows]
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    init_db()
    print("✓ Starting Flask server at http://localhost:5000")
    print("  Press Ctrl+C to stop")
    app.run(debug=True, port=5000)
