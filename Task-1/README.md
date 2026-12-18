# CodeAlpha - Language Translation Tool

## Features
- Text input
- Source and target language selection
- Automatic source-language detection
- Translation using the `deep-translator` Python package
- Streamlit web interface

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

The app opens in your browser. An internet connection is required for translation.

## Important
This educational version uses the Google Translate service through `deep-translator`.
It is not an official Google Cloud Translation API integration and may be subject to service limits or changes.
