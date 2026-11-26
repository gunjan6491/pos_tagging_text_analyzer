
# POS Tagger & Text Analyzer

A web-based Natural Language Processing (NLP) application built using Python, NLTK, and Flask. This project performs Part-of-Speech (POS) tagging and provides useful text statistics through a simple and user-friendly interface.

## Features

- Part-of-Speech (POS) tagging
- Word count
- Sentence count
- Character count
- Unique word count
- Word frequency analysis
- Interactive web interface
- Flask-based backend

## Technologies Used

- Python
- NLTK
- Flask
- HTML
- CSS
- Gunicorn

## Project Structure

```text
POS_Tagging_Text_Analyzer/
│
├── app.py
├── post_agging.py
├── text_analyzer.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## Installation

1. Clone this repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd POS_Tagging_Text_Analyzer
```

3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python app.py
```

5. Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## How It Works

1. Enter text into the input box.
2. Submit the text for analysis.
3. The application performs POS tagging using NLTK.
4. The text analyzer calculates text statistics and word frequencies.
5. The results are displayed on the web page.

## Live Demo

(https://pos-tagging-text-analyzer-1.onrender.com/)

## Author

Gunjan Aswani

B.Tech Artificial Intelligence & Machine Learning
