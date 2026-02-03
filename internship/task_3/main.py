import nltk
nltk.download('punkt')


from tkinter import *
import nltk
from nltk.tokenize import word_tokenize
from difflib import get_close_matches

# ---------------- FAQ DATA ---------------- #
faq = {
    "hello": "Hello! How can I help you?",
    "hi": "Hi there! Ask me a question.",
    "what is your name": "I am a FAQ Chatbot.",
    "what is task 3": "Task 3 is to build an NLP-based chatbot.",
    "what is python": "Python is a high-level programming language.",
    "what is attendance": "Attendance records presence or absence.",
    "how is attendance calculated": "Attendance is calculated as present days divided by total days.",
    "bye": "Goodbye! Have a nice day."
}

questions = list(faq.keys())

# ---------------- NLP PROCESSING ---------------- #
def preprocess(text):
    tokens = word_tokenize(text.lower())
    return " ".join(tokens)

processed_questions = [preprocess(q) for q in questions]

# ---------------- CHATBOT LOGIC ---------------- #
def get_response():
    user_input = user_entry.get()
    chat_box.insert(END, f"You: {user_input}\n")

    processed_input = preprocess(user_input)

    if user_input.lower() == "bye":
        chat_box.insert(END, f"Bot: {faq['bye']}\n")
        user_entry.delete(0, END)
        return

    match = get_close_matches(
        processed_input,
        processed_questions,
        n=1,
        cutoff=0.6
    )

    if match:
        index = processed_questions.index(match[0])
        response = faq[questions[index]]
    else:
        response = "Sorry, I don't understand your question."

    chat_box.insert(END, f"Bot: {response}\n\n")
    user_entry.delete(0, END)

# ---------------- GUI ---------------- #
window = Tk()
window.title("FAQ Chatbot")
window.geometry("500x400")

chat_box = Text(window, height=15, width=58)
chat_box.pack(pady=10)
chat_box.insert(END, "Bot: Hello! I am a FAQ Chatbot.\n\n")

user_entry = Entry(window, width=40)
user_entry.pack(side=LEFT, padx=10, pady=10)

send_button = Button(
    window,
    text="Send",
    command=get_response,
    padx=10,
    pady=5
)
send_button.pack(side=LEFT)

exit_button = Button(
    window,
    text="Exit",
    command=window.destroy,
    padx=10,
    pady=5
)
exit_button.pack(side=LEFT, padx=5)

window.mainloop()
