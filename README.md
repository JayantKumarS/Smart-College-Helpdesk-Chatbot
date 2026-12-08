# 🎓 Smart College Helpdesk Chatbot

An AI-powered college helpdesk chatbot developed for **Lakshmi Narain College of Technology (LNCT), Bhopal**. The application helps students and applicants get information about admissions, courses, fees, hostels and other college-related queries through a simple conversational interface.

Built using **Python, Streamlit and Google's Gemini API**, the chatbot uses a predefined college knowledge base to generate relevant responses while following instructions to avoid unsupported information.

---

## ✨ Features

- **AI-powered question answering:** Ask college-related questions in natural language.
- **College knowledge base:** Uses locally maintained Markdown files containing college information.
- **Admission information:** Get details about eligibility, admission procedures and required documents.
- **Course information:** Explore available undergraduate and postgraduate programmes.
- **Fee information:** Access available fee details and refund-related information, with applicable year qualifications.
- **Hostel and campus facilities:** Find information about accommodation, mess, transport and facilities.
- **Session-based chat history:** View previous messages during the current chat session.
- **Quick question suggestions:** Use predefined questions from the sidebar.
- **Clear chat:** Start a fresh conversation.
- **Fallback response:** If the requested information is unavailable, the chatbot is instructed to provide the college's official contact details.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.10+ | Core programming language |
| Streamlit | Web interface and chat functionality |
| Google Gemini API | AI-powered response generation |
| `google-genai` | Python SDK for Gemini API integration |
| `python-dotenv` | Loading environment variables |
| Markdown | Storing college information |
| Git & GitHub | Version control and source code hosting |

---

## ⚙️ How It Works

The chatbot follows a simple prompt-based architecture:

1. **Load college information:** At application startup, the system reads all `.md` and `.txt` files from the `data/` directory.
2. **Receive a question:** The user enters a question through the Streamlit chat interface.
3. **Prepare the prompt:** The application combines the chatbot's instructions, college information and conversation history.
4. **Generate a response:** The prompt is sent to Google's Gemini API.
5. **Display the answer:** The generated response is displayed in the chat interface and stored in the current session history.

The complete college knowledge base is included in the prompt because the project uses a relatively small collection of information files. A separate retrieval system or vector database is not required.

---

## 📁 Project Structure

```text
Smart-College-Helpdesk-Chatbot/
│
├── app.py                  # Main Streamlit application
├── prompts.py              # Chatbot instructions and configuration
│
├── data/                   # College knowledge base
│   ├── admissions.md       # Admission information
│   ├── contacts.md         # College contact details
│   ├── courses.md          # Available programmes
│   ├── fees.md             # Fee structure and refund information
│   └── hostel.md           # Hostel and campus facilities
│
├── tests/
│   └── test_questions.md   # Chatbot testing questions
│
├── .env                    # Private API key (not committed)
├── .gitignore              # Files excluded from Git
├── requirements.txt        # Python dependencies
├── PROJECT.md              # Project specifications
└── README.md               # Project documentation
```

---

## 🚀 Installation and Setup

Follow these steps to run the project on your local machine.

### 1. Prerequisites

Make sure you have installed:

- Python 3.10 or newer
- Git
- Visual Studio Code (recommended)

You will also need a Google Gemini API key.

### 2. Clone the Repository

Open a terminal and run:

```bash
git clone https://github.com/JayantKumarS/Smart-College-Helpdesk-Chatbot.git
```

Navigate into the project directory:

```bash
cd Smart-College-Helpdesk-Chatbot
```

### 3. Create a Virtual Environment

A virtual environment keeps the project's Python dependencies separate from other Python projects.

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
.venv\Scripts\activate.bat
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API Key

Get an API key from [Google AI Studio](https://aistudio.google.com/apikey).

Create a file named `.env` in the project's root directory and add:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace the placeholder with your actual API key.

**Important:** Never upload your `.env` file or share your API key publicly. The repository's `.gitignore` excludes this file.

The application also supports Streamlit secrets for deployments.

### 6. Run the Application

Start the chatbot using:

```bash
streamlit run app.py
```

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

Open the URL in your browser to start using the chatbot.

---

## 💬 Example Questions

You can ask questions such as:

- What are the admission requirements for B.Tech?
- Which courses does LNCT offer?
- What is the fee structure?
- Is hostel accommodation available for girls?
- What documents are required for admission?
- How can I contact the college office?
- What facilities are available in the hostel?

---

## 🔒 Knowledge-Based Responses

The chatbot is configured with instructions to:

- Answer using only the college information supplied in the knowledge base.
- Avoid guessing or inventing fees, admission dates, contact details or college rules.
- Provide a predefined fallback response when the requested information is unavailable.
- Politely redirect unrelated questions towards college-related topics.

The configured fallback message is:

> I don't have that information. Please contact the college office at info@lnct.ac.in or 0755-6185300.

The accuracy of responses depends on the correctness and freshness of the information maintained in the `data/` directory.

---

## 🧪 Testing

A collection of test questions is maintained in:

```text
tests/test_questions.md
```

The test cases cover:

- Questions that should be answered using the knowledge base.
- Different phrasings of similar questions.
- Questions whose answers are not available in the knowledge base.
- Off-topic and instruction-conflicting questions.
- Follow-up questions that depend on previous conversation context.

Testing results should be recorded as Pass or Fail after running the application.

---

## ⚠️ Limitations

- Responses depend on the information available in the local knowledge base.
- Outdated or incomplete college information may affect answer accuracy.
- Gemini API access requires an internet connection and a valid API key.
- The chatbot does not use a database, vector embeddings or a retrieval-augmented generation (RAG) system.
- Chat history is maintained only within the active Streamlit session.
- The chatbot is an informational assistant and does not replace official communication from the college.

---

## 🔮 Future Scope

Possible improvements include:

- Adding more verified college information.
- Improving support for Hindi and Hinglish queries.
- Deploying the application on Streamlit Community Cloud.
- Adding user feedback options for chatbot responses.
- Exploring retrieval-augmented generation (RAG) for a larger knowledge base.

---

## 👨‍💻 Project Information

**Project:** Smart College Helpdesk Chatbot  
**Institution:** Lakshmi Narain College of Technology (LNCT), Bhopal  
**Category:** AI / Generative AI Application  
**Repository:** [GitHub – Smart College Helpdesk Chatbot](https://github.com/JayantKumarS/Smart-College-Helpdesk-Chatbot)

---

*Developed as an academic project to demonstrate the use of Generative AI in building a college information and helpdesk application.*
