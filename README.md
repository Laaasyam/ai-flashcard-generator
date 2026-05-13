# AI Flashcard Generator

An AI-powered study assistant that generates flashcards from lecture notes and PDFs using the OpenAI API.

## Features

- AI-generated flashcards
- PDF upload support
- Subject selection
- Difficulty selection
- Downloadable flashcards
- Interactive Streamlit UI
- Study statistics dashboard

## Tech Stack

- Python
- Streamlit
- OpenAI API
- PyPDF2
- Git/GitHub

## Screenshots

### Homepage
![Homepage](screenshots/1-homepage.png)

### Generated Flashcards
![Flashcards](screenshots/3-generated-flashcards.png)

### PDF Upload
![PDF Upload](screenshots/5-pdf-upload.png)

## How to Run

1. Clone the repository

```bash
git clone YOUR_REPO_LINK
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Add your OpenAI API key to a `.env` file

```text
OPENAI_API_KEY=your_api_key_here
```

4. Run the app

```bash
streamlit run app.py
```

## Future Improvements

- Quiz mode
- User authentication
- Save flashcard sets
- Dark mode
- Flashcard history