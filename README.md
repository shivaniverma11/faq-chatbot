# 🤖 AI Chatbot for FAQs

An NLP-powered chatbot that answers frequently asked questions by matching
user queries to the most relevant FAQ using TF-IDF and cosine similarity.
Built as Task 2 of the CodeAlpha Artificial Intelligence Internship.

## Features
- Preprocesses text with NLTK: tokenization, stopword removal, lemmatization
- Matches user questions to FAQs using **TF-IDF + cosine similarity**
- Confidence-score threshold with a graceful fallback ("I'm not sure...")
- Simple, chat-style web UI with quick-suggestion chips
- Shows match confidence for transparency/debugging

## Tech Stack
- **Backend:** Python, Flask
- **NLP:** NLTK (tokenizing, stopwords, lemmatization)
- **Matching:** scikit-learn (`TfidfVectorizer`, `cosine_similarity`)
- **Frontend:** HTML, CSS, vanilla JavaScript

## Project Structure
```
faq-chatbot/
├── app.py                 # Flask app, preprocessing, TF-IDF matching
├── requirements.txt
├── data/
│   └── faqs.json           # FAQ knowledge base (question/answer pairs)
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Setup & Run

```bash
# 1. Create a virtual environment (optional but recommended)
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app (first run downloads NLTK data automatically)
python app.py
```

Then open **http://localhost:5001** in your browser.

## How It Works
1. All FAQ questions are preprocessed and converted into TF-IDF vectors at startup.
2. When a user sends a message, it goes through the same preprocessing
   (lowercase → tokenize → remove stopwords/punctuation → lemmatize).
3. The processed message is vectorized and compared against every FAQ
   vector using cosine similarity.
4. The best-matching FAQ's answer is returned — unless the similarity
   score is below a confidence threshold (0.25), in which case the bot
   admits it isn't sure.

## Customizing the Knowledge Base
Edit `data/faqs.json` — just add more `{"question": ..., "answer": ...}`
objects. No code changes needed; the TF-IDF index rebuilds automatically
on each app start.

## Possible Improvements
- Swap the fallback with a live handoff to a human agent
- Add intent classification for multi-turn conversations
- Store chat logs to identify frequently unanswered questions
- Deploy with a persistent vector index (e.g., FAISS) for large FAQ sets
