import pandas as pd
import pickle
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import nltk
from nltk.corpus import stopwords

# Download once (internet needed only first time)
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    print("Downloading NLTK stopwords...")
    nltk.download('stopwords')

# Load data
print("Loading dataset...")
df = pd.read_csv('feedback_data.csv')
print(f"Loaded {len(df)} samples")
print(f"  Positive: {(df['label']=='positive').sum()}")
print(f"  Negative: {(df['label']=='negative').sum()}")
print(f"  Neutral: {(df['label']=='neutral').sum()}")

# Split
X_train, X_test, y_train, y_test = train_test_split(
    df['text'], df['label'], test_size=0.2, random_state=42, stratify=df['label']
)

# Build pipeline: TF-IDF + Logistic Regression (better than Naive Bayes)
print("\nBuilding pipeline with Logistic Regression...")
model = Pipeline([
    ('tfidf', TfidfVectorizer(
        stop_words='english', 
        max_features=5000,
        ngram_range=(1, 2),  # Use unigrams and bigrams
        min_df=2,            # Minimum document frequency
        max_df=0.8           # Maximum document frequency
    )),
    ('clf', LogisticRegression(max_iter=200, random_state=42, solver='lbfgs'))
])

# Train
print("Training model...")
model.fit(X_train, y_train)

# Evaluate
test_accuracy = model.score(X_test, y_test)
train_accuracy = model.score(X_train, y_train)

# Cross-validation
cv_scores = cross_val_score(model, X_train, y_train, cv=5)

print(f"\n📊 Model Performance:")
print(f"  Training Accuracy: {train_accuracy:.2%}")
print(f"  Test Accuracy:     {test_accuracy:.2%}")
print(f"  Cross-Val Mean:    {cv_scores.mean():.2%} (+/- {cv_scores.std():.2%})")

# Save model
print("\nSaving model to sentiment_model.pkl...")
with open('sentiment_model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("✓ Model training complete!")
