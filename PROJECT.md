# Smart College Helpdesk Chatbot (LNCT Group of Colleges)

> **Note to AI assistant:** Read this entire file before writing or changing any code. Follow the rules in "Rules for the AI" at all times.

## 1. What this project is

A simple web chatbot that answers frequently asked questions (FAQs) about LNCT Group of Colleges. Students and applicants type a question, and the bot answers using ONLY information from our college data files. If the answer is not in the data, the bot says so and gives the college contact details.

This is a basic FAQ bot. It is NOT a trained model, and it does NOT use a vector database or embeddings.

## 2. Current status

**The MVP is working.** Scope is now frozen: no new features will be added before the presentation. Remaining work is data quality, testing, bug fixes and documentation.

### Implemented
- Chat interface in the browser (Streamlit chat UI).
- Chat history during the session.
- Answers only from the files in `data/`.
- Fallback reply when the answer is not in the data: *"I don't have that information. Please contact the college office at info@lnct.ac.in or 0755-6185300."*
- Refusal of unrelated (off-topic) questions.
- Sidebar with college name, contact details and clickable sample questions.
- "Clear chat" button.
- Model name configurable through `.env` (`GEMINI_MODEL`).

### Still to do (before the presentation, no new features)
- Complete and verify all `data/` files against official sources.
- Run `tests/test_questions.md` and fix failures (data first, prompt second).
- Take screenshots, write the report, README and PPT.
- Prepare the demo script and viva answers.

## 3. To be added (future scope)

These are NOT part of the current submission. They are listed so we can mention them in the report as future scope, and can pick one up only if time is left after everything in section 3 is done.

| Feature | What it would involve |
|---|---|
| Deployment | Host on Streamlit Community Cloud with the API key in Streamlit secrets, giving a public link |
| Feedback buttons | Thumbs up/down on each answer to find wrong answers |
| Better Hindi / Hinglish support | Currently the bot replies in the user's language, but this is only lightly tested; add proper testing and Hindi data |
| RAG with embeddings | Split documents into chunks and retrieve only the relevant ones; needed once the data is too large for one prompt |
| PDF / notice ingestion | Read prospectus and circular PDFs directly instead of hand-written text files |
| Admin page | Let staff upload or edit college information without touching code |
| Chat logging and analytics | Store questions to see what students ask most and where the bot fails |
| WhatsApp / Telegram bot | Reach students on the apps they already use |
| Voice input / output | Speak questions and hear answers |
| Login / role-based access | Separate student, applicant and staff views |
| Live data | Connect to the college ERP or website for current dates, notices and results |

## 4. Technology stack

| Purpose | Technology |
|---|---|
| Language | Python 3.10+ |
| Web UI | Streamlit (`st.chat_message`, `st.chat_input`) |
| AI model | Google Gemini API (free tier) via the `google-genai` package |
| Config / secrets | `python-dotenv` and a `.env` file |
| Knowledge base | Plain `.md` / `.txt` files in `data/` |
| Version control | Git and GitHub |
| Editor | VS Code |
| AI help used | Chat-based AI assistants for writing and debugging code |

## 5. How it works

1. App starts and reads every `.md` / `.txt` file in `data/` into one text string.
2. The user types a question in the chat box (or clicks a sample question).
3. The app sends Gemini a system prompt (rules + all college data) plus the chat history and the new question.
4. Gemini replies using only the provided data.
5. The app shows the reply and stores it in the session chat history.

Because the college FAQ data is small, all of it fits in one prompt. No retrieval step is needed.

## 6. Folder structure

```
college-helpdesk-bot/
├── app.py                 # Streamlit app: UI, data loading, Gemini call
├── prompts.py             # College name, contact details, sample questions, system prompt
├── list_models.py         # Helper: lists Gemini models available for your key (optional)
├── data/
│   ├── admissions.md
│   ├── fees.md
│   ├── courses.md
│   ├── hostel.md
│   └── contacts.md
├── tests/
│   └── test_questions.md  # Test questions with expected answers and results
├── .env                   # API key (NEVER commit this)
├── .env.example           # Template for .env (safe to commit)
├── .gitignore             # Must include .env
├── requirements.txt
├── PROJECT.md
└── README.md
```

## 7. Rules for the AI

1. Keep code **simple and beginner-friendly**. No advanced patterns or unnecessary classes.
2. Comment every function and any non-obvious line.
3. Make **one small change at a time**. Do not add features that are not requested.
4. Do not add libraries beyond those in section 5 without asking first.
5. Never hardcode the API key. Read it from the environment (`GEMINI_API_KEY`).
6. Never change the contents of `data/` files unless asked.
7. After writing code, give the exact commands to run it and a short, plain-English explanation.
8. If something may differ on Windows vs Mac, mention it.
9. When fixing an error, first explain what it means, then fix it.
10. Scope is frozen: do not implement anything from section 4 unless explicitly asked.

## 8. Rules for the chatbot's behavior (system prompt)

- Answer only from the college information provided.
- Never guess or invent fees, dates, names, phone numbers or rules.
- If the answer is not in the data, use the fallback message with contact details.
- Keep answers short, polite and clear. Use bullet points for lists.
- If the question is unrelated to the college, politely say it can only help with college queries.
- Reply in the same language the user writes in.

## 9. Data guidelines

The bot is only as good as the files in `data/`.

- One fact per line, written so it makes sense on its own (include units, year and conditions).
- Copy facts from official sources only (college website, prospectus). Note the source at the top of each file.
- Do not guess. If a fact is not known, leave the line out; a missing fact gives a safe fallback, a wrong fact gives a confidently wrong answer.
- Use the words students use ("fees", "hostel", "last date").
- Remove all `[FILL IN]` placeholders.
- After editing a file, save it and refresh the browser page.
- If a bot answer is wrong or missing, check the data file first, then the prompt.

Contact details live in two places that must match: `prompts.py` (sidebar and fallback message) and `data/contacts.md`. Check both whenever they change.

## 10. Setup instructions (for every team member)

```bash
# 1. Clone the repo
git clone <REPO_URL>
cd <repo-folder>

# 2. Create and activate a virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create a .env file (copy .env.example) and add your key
# GEMINI_API_KEY=your_key_here
# GEMINI_MODEL=model-name-from-list_models.py   (optional)

# 5. Run the app
streamlit run app.py
```

`requirements.txt`:
```
streamlit
google-genai
python-dotenv
```

**API key:** one person creates a free Gemini key at Google AI Studio. Share it privately (never on GitHub or in a public link). Each person creates their own local `.env`; it is not part of the repo.

**Troubleshooting**
- *"Model not found" (404):* run `python list_models.py`, pick a Flash model from the list, and set `GEMINI_MODEL` in `.env`.
- *Rate limit (429):* the free tier has limits. Wait a minute and retry.
- *Bot says "I don't have that information" for something that should be answered:* the fact is missing or unclear in `data/`.


## 11. Testing

All testing is tracked in `tests/test_questions.md`. It has five sections:

- **A:** questions the bot should answer from the data
- **B:** the same questions in different wording (including Hinglish)
- **C:** facts not in the data (bot must use the fallback)
- **D:** off-topic and tricky questions
- **E:** follow-up questions in the same chat

Expected answers are filled in from official sources, not from the bot. Failures are fixed by improving the data first and the prompt second, then re-tested. The file also contains the results summary and a "fixes made" table for the report.

## 12. Definition of done

- [x] App runs locally and replies to questions.
- [x] Fallback message works for questions not in the data.
- [x] Sidebar, sample questions and clear chat work.
- [ ] All `data/` files filled with verified information.
- [ ] At least 80% of test questions pass; 100% on Sections C and D.
- [ ] Contact details match in `prompts.py` and `data/contacts.md`.
- [ ] No API keys in the GitHub repo.
- [ ] Soft copy sent to guide by Wed 9 Dec.
- [ ] README, PPT and demo script ready before 14 Dec.
