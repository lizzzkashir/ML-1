import tkinter as tk
import joblib

model = joblib.load("model.joblib")

def predict():
    text = entry.get("1.0", "end").strip()
    if not text:
        result.config(text="Введите текст!")
        return
    label = model.predict([text])[0]
    if label == 1:
        result.config(text="ПОЗИТИВНЫЙ", fg="green")
    else:
        result.config(text="НЕГАТИВНЫЙ", fg="red")

root = tk.Tk()
root.title("Анализатор настроения")
root.geometry("400x300")

tk.Label(root, text="Введите отзыв:", font=("Arial", 12)).pack(pady=5)

entry = tk.Text(root, height=5, width=45)
entry.pack(pady=5)

tk.Button(root, text="Определить", command=predict).pack(pady=10)

result = tk.Label(root, text="", font=("Arial", 14, "bold"))
result.pack(pady=10)

root.mainloop()