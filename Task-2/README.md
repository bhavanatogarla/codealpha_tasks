# CodeAlpha - FAQ Chatbot

## Features
- Chat-style interface
- FAQ question and answer dataset
- Text preprocessing and TF-IDF vectorization
- Cosine similarity to find the closest FAQ
- A fallback message for unrelated questions

## Run on Windows
1. Install Python 3.10 or newer.
2. Open Command Prompt inside this folder.
3. Create a virtual environment:
   `py -m venv venv`
4. Activate it:
   `venv\Scripts\activate`
5. Install packages:
   `python -m pip install -r requirements.txt`
6. Start the application:
   `python -m streamlit run app.py`

## Customize
Open `app.py` and add your own question-answer dictionaries to the `FAQS` list.
Keep each item in this format:
`{"question": "Your question?", "answer": "Your answer."}`

## Concepts used
- NLP (Natural Language Processing)
- TF-IDF
- Cosine similarity
- Streamlit
