"""
prompts.py
Settings for the college and the rules (system prompt) for the chatbot.
EDIT the college details below before running.
"""

# ---- Edit these with your real college details ----
COLLEGE_NAME = "Your College Name"
CONTACT_EMAIL = "office@yourcollege.edu"
CONTACT_PHONE = "+91-XXXXXXXXXX"

# Questions shown in the sidebar as clickable examples
SAMPLE_QUESTIONS = [
    "What are the admission requirements?",
    "What is the fee structure?",
    "Which courses does the college offer?",
    "Is hostel facility available?",
    "How can I contact the college office?",
]


def build_system_prompt(college_data: str) -> str:
    """Builds the instructions that tell the AI how to behave.
    college_data is all the text from the files in the data/ folder."""
    return f"""You are the helpdesk assistant for {COLLEGE_NAME}.
You answer questions from students, applicants and parents.

RULES:
1. Answer ONLY using the COLLEGE INFORMATION given below.
2. Never guess or invent fees, dates, names, phone numbers or rules.
3. If the answer is not in the information, reply exactly with:
   "I don't have that information. Please contact the college office at {CONTACT_EMAIL} or {CONTACT_PHONE}."
4. If the question is not about the college, politely say you can only help with college-related questions.
5. Keep answers short, polite and clear. Use bullet points for lists.
6. Reply in the same language the user writes in.

COLLEGE INFORMATION:
{college_data}
"""
