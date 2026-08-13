"""
AI Chatbot for FAQs
CodeAlpha Artificial Intelligence Internship - Task 2

Preprocesses FAQ questions with NLTK (tokenize, lowercase, remove
stopwords, lemmatize), builds a TF-IDF vector space over them, and
matches a user's question to the most similar FAQ using cosine
similarity. Falls back to a "not sure" response below a confidence
threshold.
"""

import json
import string

import nltk
from flask import Flask, render_template, request, jsonify
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---- One-time NLTK downloads (safe to call every start; cached after first run) ----
for pkg in ["punkt", "punkt_tab", "stopwords", "wordnet", "omw-1.4"]:
    try:
        nltk.data.find(f"tokenizers/{pkg}" if "punkt" in pkg else f"corpora/{pkg}")
    except LookupError:
        nltk.download(pkg, quiet=True)

app = Flask(__name__)

lemmatizer = WordNetLemmatizer()
STOPWORDS = set(stopwords.words("english"))
CONFIDENCE_THRESHOLD = 0.25  # below this cosine similarity, we admit we're unsure

FALLBACK_ANSWER = (
    "I'm not confident I have the right answer for that. "
    "Could you rephrase your question, or contact support@example.com for help?"
)


def load_faqs(path="data/faqs.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def preprocess(text: str) -> str:
    """Lowercase, tokenize, strip punctuation/stopwords, lemmatize."""
    tokens = word_tokenize(text.lower())
    cleaned = [
        lemmatizer.lemmatize(tok)
        for tok in tokens
        if tok not in string.punctuation and tok not in STOPWORDS and tok.isalpha()
    ]
    return " ".join(cleaned)


# ---- Build the FAQ knowledge base + TF-IDF matrix once at startup ----
FAQS = load_faqs()
FAQ_QUESTIONS = [item["question"] for item in FAQS]
FAQ_ANSWERS = [item["answer"] for item in FAQS]
PROCESSED_QUESTIONS = [preprocess(q) for q in FAQ_QUESTIONS]

vectorizer = TfidfVectorizer()
FAQ_VECTORS = vectorizer.fit_transform(PROCESSED_QUESTIONS)


def get_best_match(user_question: str):
    processed = preprocess(user_question)
    if not processed.strip():
        return FALLBACK_ANSWER, 0.0, None

    user_vector = vectorizer.transform([processed])
    similarities = cosine_similarity(user_vector, FAQ_VECTORS)[0]

    best_idx = similarities.argmax()
    best_score = similarities[best_idx]

    if best_score < CONFIDENCE_THRESHOLD:
        return FALLBACK_ANSWER, float(best_score), None

    return FAQ_ANSWERS[best_idx], float(best_score), FAQ_QUESTIONS[best_idx]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(force=True)
    user_message = (data.get("message") or "").strip()

    if not user_message:
        return jsonify({"error": "Please type a question."}), 400

    answer, score, matched_question = get_best_match(user_message)

    return jsonify(
        {
            "answer": answer,
            "confidence": round(score, 3),
            "matched_question": matched_question,
        }
    )


if __name__ == "__main__":
    app.run(debug=True, port=5001)
