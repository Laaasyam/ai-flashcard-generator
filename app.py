import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os
import PyPDF2

# ------------------------
# LOAD API KEY
# ------------------------

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

# ------------------------
# PAGE CONFIG
# ------------------------

st.set_page_config(
    page_title="AI Flashcard Generator",
    page_icon="📚",
    layout="wide"
)

# ------------------------
# CUSTOM STYLING
# ------------------------

st.markdown("""
<style>

.main {
    padding: 2rem;
}

.stButton > button {
    width: 100%;
    border-radius: 12px;
    height: 3.2em;
    font-size: 18px;
    font-weight: bold;
    background-color: #ff4b4b;
    color: white;
    border: none;
    margin-top: 10px;
}

.stButton > button:hover {
    background-color: #ff2b2b;
    color: white;
}

textarea {
    font-size: 16px !important;
}

</style>
""", unsafe_allow_html=True)

# ------------------------
# SIDEBAR
# ------------------------

st.sidebar.title("⚙️ Settings")

subject = st.sidebar.selectbox(
    "Choose Subject",
    ["Computer Science", "Biology", "Math", "General"]
)

difficulty = st.sidebar.selectbox(
    "Difficulty",
    ["Beginner", "Intermediate", "Advanced"]
)

num_cards = st.sidebar.slider(
    "Number of Flashcards",
    3,
    15,
    5
)

# ------------------------
# MAIN TITLE
# ------------------------

st.title("📚 AI Flashcard Generator")

st.markdown("""
### AI-Powered Study Assistant

Generate flashcards from lecture notes and PDFs using OpenAI.  
Perfect for studying computer science, biology, math, and more.
""")

st.info(
    "Upload a PDF or paste notes below to generate AI-powered flashcards."
)

# ------------------------
# EXAMPLE NOTES BUTTON
# ------------------------

if st.button("Load Example Notes"):

    st.session_state.example_notes = """
Binary search is an efficient algorithm for finding elements in sorted arrays.

Hash tables store key-value pairs and provide average O(1) lookup time.

Trees are hierarchical data structures used in databases and file systems.

Collision handling methods include chaining and open addressing.
"""

# ------------------------
# PDF UPLOAD
# ------------------------

uploaded_file = st.file_uploader(
    "Upload a PDF",
    type=["pdf"]
)

notes = ""

if uploaded_file is not None:

    pdf_reader = PyPDF2.PdfReader(uploaded_file)

    for page in pdf_reader.pages:

        extracted_text = page.extract_text()

        if extracted_text:
            notes += extracted_text

# ------------------------
# TEXT INPUT
# ------------------------

default_text = st.session_state.get("example_notes", "")

manual_notes = st.text_area(
    "Or paste your notes here:",
    value=default_text,
    height=300
)

if manual_notes:
    notes += manual_notes

# ------------------------
# GENERATE BUTTON
# ------------------------

generate = st.button("Generate Flashcards")

# ------------------------
# GENERATE FLASHCARDS
# ------------------------

if generate:

    if not notes.strip():

        st.warning("Please upload a PDF or paste notes first.")

    else:

        with st.spinner("Generating AI flashcards..."):

            prompt = f"""
You are an AI study assistant.

Generate {num_cards} high-quality flashcards.

Subject: {subject}
Difficulty: {difficulty}

Requirements:
- Create concise but accurate questions
- Make answers clear and educational
- Focus on important concepts
- Avoid repeating information

Notes:
{notes}

Format exactly like this:

Q: question here
A: answer here

Q: question here
A: answer here
"""

            try:

                response = client.chat.completions.create(
                    model="gpt-4.1-mini",
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                )

                flashcards = response.choices[0].message.content

            except Exception as e:

                st.error(
                    "OpenAI API error. Please check billing or API quota."
                )

                st.stop()

        # ------------------------
        # SUCCESS MESSAGE
        # ------------------------

        st.success("Flashcards generated successfully!")

        # ------------------------
        # DISPLAY FLASHCARDS
        # ------------------------

        st.subheader("🧠 Generated Flashcards")

        st.write(flashcards)

        # ------------------------
        # DOWNLOAD BUTTON
        # ------------------------

        st.download_button(
            label="⬇️ Download Flashcards",
            data=flashcards,
            file_name="flashcards.txt",
            mime="text/plain"
        )

        # ------------------------
        # STUDY STATISTICS
        # ------------------------

        st.subheader("📊 Study Statistics")

        col1, col2, col3 = st.columns(3)

        col1.metric("Flashcards", num_cards)
        col2.metric("Subject", subject)
        col3.metric("Difficulty", difficulty)

# ------------------------
# TECH STACK SECTION
# ------------------------

st.markdown("---")

st.markdown("""
### 🛠️ Tech Stack

- Python
- Streamlit
- OpenAI API
- PyPDF2
- Git/GitHub
""")

# ------------------------
# FOOTER
# ------------------------

st.markdown("---")

st.caption(
    "Built with Python, Streamlit, OpenAI API, and PyPDF2"
)