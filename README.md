# AI Flashcard Generator

An AI-powered study assistant that generates flashcards from lecture notes and PDFs using OpenAI.

---

## Features

- Upload PDFs
- Paste lecture notes
- AI-generated flashcards
- Adjustable difficulty levels
- Subject customization
- Beginner to advanced study support
- Modern Streamlit UI

---

## Tech Stack

- Python
- Streamlit
- OpenAI API
- PyPDF2
- Git/GitHub

---

## Screenshots

### Home Page
![Home](screenshots/1%20home.png)

### Flashcard Generation
![Generated](screenshots/11%20generated.png)

---

## Installation

```bash
git clone https://github.com/Laasyam/ai-flashcard-generator

cd ai-flashcard-generator

pip install -r requirements.txt

streamlit run app.py
```

---

## Environment Variables

Create a `.env` file in the project folder:

```env
OPENAI_API_KEY=your_api_key_here
```

---

## Future Improvements

- Quiz mode
- Flashcard export
- User authentication
- Database storage
- Spaced repetition system
