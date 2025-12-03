import tkinter as tk
from transformers import pipeline

classifier = pipeline("sentiment-analysis")

def analyze_sentiment():
    text = text_input.get("1.0", tk.END).strip()
    if not text:
        result_label.config(text="Enter the text first.")
        return

    result = classifier(text)[0]
    label = result["label"]
    score = result["score"]

    label_translated = "Positive" if label == "POSITIVE" else "Negative"
    result_label.config(
        text=f"Classifier: {label_translated}\nAccuracy: {score:.2f}"
    )

def clear_text():
    text_input.delete("1.0", tk.END)
    result_label.config(text="") 

root = tk.Tk()
root.title("Sentiment Analysis - Transformers")
root.geometry("600x400")

tk.Label(root, text="Enter the text to analyze:", font=("Arial", 12)).pack(pady=5)
text_input = tk.Text(root, height=10, width=60)
text_input.pack()

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Analyze Sentiment",
    command=analyze_sentiment,
    bg="#007ACC",
    fg="white",
    font=("Arial", 10),
    width=15
).pack(side=tk.LEFT, padx=10)

tk.Button(
    button_frame,
    text="Clear Text",
    command=clear_text,
    bg="#f44336",
    fg="white",
    font=("Arial", 10),
    width=15
).pack(side=tk.LEFT, padx=10)

result_label = tk.Label(root, text="", font=("Arial", 12), fg="green")
result_label.pack()

root.mainloop()
