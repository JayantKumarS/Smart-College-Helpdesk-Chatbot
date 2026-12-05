# Smart College Helpdesk Chatbot

> **Note to AI coding assistant:** Read this entire file before writing or changing any code. Follow the rules in "Rules for the AI" at all times. Before modifying anything, inspect the existing repository, read PROJECT.md completely, and follow its requirements. Never introduce additional technologies or features without approval.

## 1. What this project is

A simple web chatbot that answers frequently asked questions (FAQs) about our college. Students and applicants type a question, and the bot answers using ONLY information from our college data files. If the answer is not in the data, the bot says so and gives the college contact details.

This is a basic FAQ bot. It is NOT a trained model, and it does NOT use a vector database.

## 2. Who the team is

- 4 students, all complete beginners in programming.
- All code is written with AI assistance, so the code must be **simple, well commented, and easy to explain** in a viva.
- Timeline: **2 weeks**.

## 3. Features

### Must have (MVP)
- Chat interface in the browser (user types a question, bot replies).
- Chat history shown during the session.
- Bot answers only from the files in the `data/` folder.
- Fallback reply when the answer is not in the data: *"I don't have that information. Please contact the college office at [EMAIL] or [PHONE]."*
- A sidebar with sample questions and the college name.

### Nice to have (only if time remains, in this order)
1. 👍 / 👎 feedback buttons.
2. Hindi / Hinglish question support.
3. "Clear chat" button.
4. Deployment on Streamlit Community Cloud.

### Out of scope (do NOT build)
Login system, database, vector search/embeddings, admin panel, WhatsApp/Telegram integration, voice, payments.

## 4. Technology stack

| Purpose | Technology |
|---|---|
| Language | Python 3.10+ |
| Web UI | Streamlit (use `st.chat_message` and `st.chat_input`) |
| AI model | Google Gemini API (free tier), via the `google-genai` Python package |
| Config / secrets | `python-dotenv` and a `.env` file (local), Streamlit secrets (deployed) |
| Knowledge base | Plain `.txt` / `.md` files in `data/` |
| Version control | Git and GitHub |
| Editor | VS Code |
| Hosting | Streamlit Community Cloud (free) |

## 5. How it works

1. App starts and reads every `.txt` / `.md` file in `data/` into one text string.
2. User types a question in the chat box.
3. App sends to Gemini: a system prompt (rules + all college data) plus the chat history and the new question.
4. Gemini replies using only the provided data.
5. App displays the reply and stores it in the session chat history.

Because the college FAQ data is small, all of it fits in one prompt. No retrieval step is needed.

## 6. Folder structure

```
college-helpdesk-bot/
├── app.py               # Streamlit app: UI + chat logic
├── prompts.py           # System prompt text (rules for the bot)
├── data_loader.py       # Reads all files from data/
├── data/
│   ├── admissions.md
│   ├── fees.md
│   ├── courses.md
│   ├── hostel.md
│   ├── exams.md
│   ├── scholarships.md
│   ├── placements.md
│   └── contacts.md
├── tests/
│   └── test_questions.md  # 30-50 test questions with expected answers
├── .env                 # API key (NEVER commit this)
├── .gitignore           # Must include .env
├── requirements.txt
├── PROJECT.md
└── README.md
```

## 7. Rules for the AI (important)

1. Keep code **simple and beginner-friendly**. No advanced patterns, no unnecessary classes.
2. Add a **comment on every function** and on any non-obvious line.
3. Make **one small change at a time**. Do not add features that are not requested.
4. Do not add libraries beyond those in section 4 without asking first.
5. Never hardcode the API key. Read it from the environment (`GEMINI_API_KEY`).
6. Never change the contents of `data/` files unless asked.
7. After writing code, give the exact commands to run it and a short, plain-English explanation of what each part does.
8. If something might break on Windows vs Mac, mention it.
9. When fixing an error, first explain what the error means, then fix it.

## 8. Rules for the chatbot's behavior (system prompt requirements)

- Answer only from the college data provided.
- Never guess or invent fees, dates, names, phone numbers, or rules.
- If the answer is not in the data, use the fallback message with contact details.
- Keep answers short, polite, and clear. Use bullet points for lists.
- If the user asks something unrelated to the college, politely say it can only help with college queries.
- Reply in the same language the user writes in (English or Hindi/Hinglish).

## 9. Setup instructions (for every team member)

```bash
# 1. Clone the repo
git clone <REPO_URL>
cd college-helpdesk-bot

# 2. Create and activate a virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create a .env file with your key
# GEMINI_API_KEY=your_key_here

# 5. Run the app
streamlit run app.py
```

`requirements.txt` should contain:
```
streamlit
google-genai
python-dotenv
```

## 10. Team roles

| Member | Role | Main responsibility |
|---|---|---|
| Member 1 | Chat UI | `app.py` interface, sidebar, styling |
| Member 2 | AI connection | Gemini API call, `prompts.py` |
| Member 3 | Data | All files in `data/` (accurate, from official sources) |
| Member 4 | Testing and docs | `test_questions.md`, README, report, PPT, demo |

Everyone must be able to explain the whole project, not just their part.

## 11. Two-week plan

| Days | Goal |
|---|---|
| 1-2 | Setup: Python, VS Code, GitHub repo, API key, project runs on everyone's laptop |
| 3-4 | Basic chatbot works (UI + Gemini reply, no college data yet) |
| 5-7 | Data files ready; bot loads them and answers from them; fallback message works |
| 8-10 | Run all test questions, fix wrong answers by improving data or prompt; add sidebar and chat history polish |
| 11-12 | Nice-to-have features (feedback buttons, Hindi), deploy to Streamlit Cloud |
| 13 | Report, PPT, README, demo script, viva practice |
| 14 | Buffer day. Final testing. No new features. |

## 12. Git workflow

- One shared GitHub repo. Each member works on their own branch (`ui`, `ai`, `data`, `docs`).
- Run `git pull` before starting work each day.
- Commit whenever something works: `git commit -m "Add sidebar with sample questions"`.
- Merge into `main` at least every 2 days. Only merge working code.
- **Never commit `.env`.**

## 13. Testing

Maintain `tests/test_questions.md` with 30-50 questions in this format:

```
Q: What is the B.Tech first-year fee?
Expected: <answer from official data>
Result: Pass / Fail
```

Include: normal questions, differently worded versions of the same question, questions with no answer in the data (bot must use the fallback), and off-topic questions.

## 14. Viva preparation checklist

Each member should be able to explain:
- What is an LLM and what is an API?
- Why did we restrict answers to our own data?
- What does the system prompt do?
- What is Streamlit and why did we choose it?
- How do we store the API key safely, and why?
- What happens if the data is wrong or outdated?
- What are the limitations, and what would we improve (e.g. RAG with embeddings, admin upload, WhatsApp)?

## 15. Definition of done

- [ ] App runs locally from a fresh clone using the setup steps.
- [ ] Answers at least 80% of the test questions correctly.
- [ ] Uses the fallback message for questions not in the data.
- [ ] No API keys in the GitHub repo.
- [ ] README, report, PPT, and demo script are ready.
- [ ] (Bonus) Deployed with a public link.
