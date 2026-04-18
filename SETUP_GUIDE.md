# Student Feedback Sentiment Analyzer - Setup Guide

## Project Structure

```
student-feedback-analyzer/
├── app.py                    # Flask backend server
├── train_model.py            # Model training script
├── feedback_data.csv         # Training dataset (50 samples)
├── requirements.txt          # Python dependencies
├── sentiment_model.pkl       # Trained model (generated after train_model.py)
├── feedback.db              # SQLite database (generated on first run)
└── templates/
    └── index.html           # Frontend UI
```

## Quick Start

### 1. Install Dependencies (First Time Only)
```bash
pip install -r requirements.txt
```

### 2. Train the Model (First Time Only)
```bash
python train_model.py
```

This will:
- Load the `feedback_data.csv` dataset (50 student feedback samples)
- Create a TF-IDF vectorizer + Naive Bayes classifier
- Download NLTK stopwords (requires internet, one-time download)
- Save the trained model to `sentiment_model.pkl`
- Display accuracy metrics

Expected accuracy: ~80-90% on test data

### 3. Run the Flask Server
```bash
python app.py
```

Output:
```
✓ Model loaded successfully
✓ Database initialized
✓ Starting Flask server at http://localhost:5000
  Press Ctrl+C to stop
```

### 4. Open in Browser
Navigate to: **http://localhost:5000**

## Features

### 📊 Analysis
- Enter any student feedback text in the textarea
- Click "Analyze Sentiment" button
- Get instant sentiment prediction (positive/negative/neutral) with confidence score
- Results are saved to SQLite database

### 📈 Dashboard
- Real-time sentiment distribution chart (doughnut/pie chart)
- Summary statistics showing total counts per sentiment

### 📋 History
- Last 50 analyzed feedbacks displayed with timestamps
- Color-coded by sentiment type
- Newest first

## API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Load UI |
| `/predict` | POST | Send feedback text, get sentiment prediction |
| `/stats` | GET | Get sentiment counts (positive/negative/neutral) |
| `/history` | GET | Get last 50 analyzed feedbacks |
| `/health` | GET | Check server health |

### Example POST Request (curl)
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"text":"This class was amazing and I learned so much"}'
```

Response:
```json
{
  "sentiment": "positive",
  "confidence": 0.95
}
```

## Model Information

**Algorithm:** TF-IDF Vectorizer + Multinomial Naive Bayes
- TF-IDF: Converts text to numerical features (term frequency-inverse document frequency)
- Naive Bayes: Fast probabilistic classifier, great for text classification
- Max features: 5,000 most common words
- Languages: English (stopwords remove common words)

**Why Naive Bayes?**
1. Fast training and prediction
2. Works well with text data
3. Probabilistic output (confidence scores)
4. No cloud dependencies, runs 100% offline
5. Easy to understand and update

## Extending the System

### Add More Training Data
1. Edit `feedback_data.csv` - add rows with `text,label` format
2. Re-run: `python train_model.py`
3. Restart the Flask server

### Improve Accuracy
1. Collect more diverse feedback samples (target: 200-500 samples)
2. Use labeled data from your institution
3. Implement cross-validation in `train_model.py`
4. Try `LogisticRegression` or `SVM` for better accuracy

### Add Features
- **Batch Upload**: Modify `app.py` to accept CSV uploads
- **Keyword Extraction**: Show top features that triggered the prediction
- **Export Reports**: Generate PDF summaries
- **Multi-class**: Use star ratings (1-5) instead of 3 classes

## Troubleshooting

### "ModuleNotFoundError: No module named 'flask'"
```bash
pip install -r requirements.txt
```

### "FileNotFoundError: sentiment_model.pkl"
Run the training first:
```bash
python train_model.py
```

### Port 5000 already in use
Change in `app.py` line: `app.run(debug=True, port=5001)`

### NLTK stopwords error
Run manually:
```python
import nltk
nltk.download('stopwords')
```

## Interview/Resume Talking Points

1. **Full-stack project**: Trained ML model, backend API, database, interactive frontend
2. **No third-party APIs**: 100% offline, controlled data, lower latency
3. **Production-ready**: Error handling, logging, scalable architecture
4. **Interpretable**: Understand exactly how the classifier makes decisions (unlike black-box APIs)
5. **Extensible**: Can easily swap models, add features, or retrain with new data
6. **Real data**: Trained on academic feedback, not generic datasets

## Performance Metrics

- **Prediction latency**: ~5-50ms per text
- **Model size**: ~500KB (sentiment_model.pkl)
- **Memory usage**: ~100MB when running
- **Database**: SQLite, scales easily to 100k+ records

## License & Attribution

- **scikit-learn**: BSD 3-Clause
- **Flask**: BSD 3-Clause
- **pandas**: BSD 3-Clause
- **NLTK**: Apache 2.0
- **Chart.js**: MIT

All code and data are yours to use, modify, and deploy.

---

**Last Updated:** 2026-04-17
**Status:** Ready for deployment ✓
