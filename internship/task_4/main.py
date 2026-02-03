import pandas as pd
from tkinter import *
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

# ---------------- LOAD DATA FROM CSV ---------------- #
df = pd.read_csv("spam.csv")

# Convert labels to numeric
df["v1"] = df["v1"].map({"ham": 0, "spam": 1})

X = df["v2"]   # messages
y = df["v1"]   # labels

# ---------------- TRAIN MODEL ---------------- #
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

vectorizer = TfidfVectorizer(stop_words="english")
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

model = MultinomialNB()
model.fit(X_train_vec, y_train)

accuracy = accuracy_score(y_test, model.predict(X_test_vec))

# ---------------- GUI FUNCTION ---------------- #
def check_spam():
    message = text_box.get("1.0", END).strip()
    if not message:
        result_label.config(text="⚠ Please enter a message", fg="orange")
        return

    msg_vec = vectorizer.transform([message])
    prediction = model.predict(msg_vec)[0]

    if prediction == 1:
        result_label.config(text="🚨 SPAM MESSAGE", fg="red")
    else:
        result_label.config(text="✅ NOT SPAM", fg="green")

# ---------------- GUI ---------------- #
window = Tk()
window.title("Spam Detection System")
window.geometry("520x360")

Label(
    window,
    text="Spam Email Detection (CSV Based)",
    font=("Arial", 14, "bold")
).pack(pady=10)

Label(window, text="Enter Email / Message:").pack()

text_box = Text(window, height=6, width=60)
text_box.pack(pady=5)

Button(
    window,
    text="Check Spam",
    command=check_spam,
    padx=15,
    pady=8
).pack(pady=10)

result_label = Label(window, text="", font=("Arial", 12, "bold"))
result_label.pack(pady=5)

Label(
    window,
    text=f"Model Accuracy: {accuracy*100:.2f}%",
    fg="blue"
).pack(pady=5)

window.mainloop()
