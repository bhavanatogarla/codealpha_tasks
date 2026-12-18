
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="AI FAQ Chatbot", page_icon="🤖", layout="centered")

FAQS = [
    {
        "question": "What is the AI internship?",
        "answer": "It is an internship program focused on learning and building practical Artificial Intelligence projects."
    },
    {
        "question": "How many tasks should I complete?",
        "answer": "According to the task instructions you shared, you must complete at least two tasks. The instructions also mention completing any two or three tasks."
    },
    {
        "question": "Which AI projects are available?",
        "answer": "The listed projects are Language Translation Tool, FAQ Chatbot, Music Generation with AI, and Object Detection and Tracking."
    },
    {
        "question": "Where should I upload my source code?",
        "answer": "Upload your complete source code to GitHub in a repository named CodeAlpha_ProjectName."
    },
    {
        "question": "Do I need to post my project on LinkedIn?",
        "answer": "Yes. The instructions ask you to post a video explaining your project on LinkedIn and include your GitHub repository link."
    },
    {
        "question": "How do I submit my completed task?",
        "answer": "Submit your completed task using the submission form shared in your respective WhatsApp group."
    },
    {
        "question": "Will I receive a certificate?",
        "answer": "The instructions say that a completion certificate is provided when the internship completion criteria are met."
    },
    {
        "question": "What is a letter of recommendation?",
        "answer": "It is a recommendation letter that may be provided based on your internship performance."
    },
    {
        "question": "What is NLP?",
        "answer": "NLP stands for Natural Language Processing. It helps computers process and understand human language."
    },
    {
        "question": "What is TF-IDF?",
        "answer": "TF-IDF is a technique that gives importance to words based on how often they appear in a document and how uncommon they are across documents."
    },
    {
        "question": "What is cosine similarity?",
        "answer": "Cosine similarity measures how similar two text vectors are. A score closer to 1 means the vectors are more similar."
    },
    {
        "question": "What is Streamlit?",
        "answer": "Streamlit is a Python library used to create interactive web applications quickly."
    },
    {
        "question": "What is a GitHub repository?",
        "answer": "A GitHub repository is an online place to store, manage, and share project files and source code."
    },
    {
        "question": "What is an AI model?",
        "answer": "An AI model is a computer program trained or designed to identify patterns, make predictions, or perform tasks."
    },
    {
        "question": "What should I do if translation is not working?",
        "answer": "Check your internet connection, confirm that the language selection is valid, and try again."
    }
]

questions = [item["question"] for item in FAQS]
answers = [item["answer"] for item in FAQS]

vectorizer = TfidfVectorizer()
question_vectors = vectorizer.fit_transform(questions)


def get_answer(user_question):

    user_question = user_question.lower().strip()

    greetings = {
        "hi": "Hello! 👋 Welcome to AI FAQ Chatbot! How can I help you?",
        "hello": "Hi there! 😊 Ask me anything about CodeAlpha.",
        "hey": "Hey! 👋 How can I help you today?",
        "good morning": "Good morning! ☀️ Welcome to CodeAlpha FAQ Chatbot.",
        "good afternoon": "Good afternoon! 😊 How can I help you?",
        "good evening": "Good evening! 🌙 How can I help you?",
        "thank you": "You're welcome! 😊 Happy to help.",
        "thanks": "You're welcome! ❤️",
        "bye": "Goodbye! 👋 All the best for your internship!"
    }

    if user_question in greetings:
        return greetings[user_question], None, 1.0

    user_vector = vectorizer.transform([user_question])
    scores = cosine_similarity(user_vector, question_vectors)

    best_index = scores.argmax()
    best_score = scores[0, best_index]

    if best_score < 0.12:
        return "Sorry, I couldn't find a close FAQ. Please try asking in a different way.", None, best_score

    return answers[best_index], questions[best_index], best_score


st.title("🤖 AI FAQ Chatbot")

st.write(
    "Ask a question about the CodeAlpha AI internship. "
    "The chatbot finds the closest matching FAQ using NLP."
)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_question = st.chat_input("Type your question here...")

if user_question:

    st.session_state.chat_history.append(
        {"role": "user", "content": user_question}
    )

    answer, matched_question, score = get_answer(user_question)

    st.session_state.chat_history.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("user"):
        st.write(user_question)

    with st.chat_message("assistant"):
        st.write(answer)

        if matched_question:
            st.caption(
                f"Matched FAQ: {matched_question} | Similarity: {score:.2f}"
            )

with st.sidebar:
    st.subheader("Example questions")

    st.write("- Hi")
    st.write("- Hello")
    st.write("- How many tasks should I complete?")
    st.write("- Where should I upload my code?")
    st.write("- What is NLP?")
    st.write("- How do I submit my project?")

    if st.button("Clear chat"):
        st.session_state.chat_history = []
        st.rerun()

st.caption(
    "This is a retrieval-based FAQ chatbot using TF-IDF and cosine similarity."
)
