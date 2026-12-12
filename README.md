StudyMate AI 📚
StudyMate AI is a lightweight LLM-powered study assistant built with Python, Streamlit, and the OpenAI API.
Features
Explain academic topics at beginner, intermediate, or exam-preparation level.
Generate concise revision notes.
Create multiple-choice questions with answers and explanations.
Make Q&A flashcards.
Download generated study material as a text file.
Run locally
Install Python 3.10 or newer.
Clone this repository and open the project folder.
Create and activate a virtual environment:
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate


Install dependencies:
pip install -r requirements.txt
Start the app:
streamlit run app.py
Paste your OpenAI API key into the sidebar. The app sends prompts to the selected OpenAI model.
Security
Never paste an API key into source code.
Never commit .env or .streamlit/secrets.toml.
API usage may incur charges under your OpenAI account.
Tech stack
Python · Streamlit · OpenAI API
Author
suhaaskolla08-kol
Project note
This is a personal portfolio project. Add screenshots, a short demo recording, and any improvements you make before presenting it as completed work.
