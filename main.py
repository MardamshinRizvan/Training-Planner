import tkinter as tk
from tkinter import ttk, messagebox
import json
from datetime import datetime

DATA_FILE = "data.json"

class TrainingPlanner:
    def __init__(self, root):
        self.root = root
        self.root.title("Training Planner")

        self.data = []
        self.load_data()

        # Inputs
        tk.Label(root, text="Дата (YYYY-MM-DD)").grid(row=0, column=0)
        self.date_entry = tk.Entry(root)
        self.date_entry.grid(row=0, column=1)

        tk.Label(root, text="Тип тренировки").grid(row=1, column=0)
        self.type_entry = tk.Entry(root)
        self.type_entry.grid(row=1, column=1)

        tk.Label(root, text="Длительность (мин)").grid(row=2, column=0)
        self.duration_entry = tk.Entry(root)
        self.duration_entry.grid(row=2, column=1)

        tk.Button(root, text="Добавить тренировку", command=self.add_training).grid(row=3, column=0, columnspan=2)

        # Filter
        tk.Label(root, text="Фильтр по типу").grid(row=4, column=0)
        self.filter_type = tk.Entry(root)
        self.filter_type.grid(row=4, column=1)

        tk.Label(root, text="Фильтр по дате").grid(row=5, column=0)
        self.filter_date = tk.Entry(root)
        self.filter_date.grid(row=5, column=1)

        tk.Button(root, text="Применить фильтр", command=self.apply_filter).grid(row=6, column=0, columnspan=2)

        # Table
        self.tree = ttk.Treeview(root, columns=("date", "type", "duration"), show="headings")
        self.tree.heading("date", text="Дата")
        self.tree.heading("type", text="Тип")
        self.tree.heading("duration", text="Длительность")
        self.tree.grid(row=7, column=0, columnspan=2)

        self.refresh_table(self.data)

    def validate(self, date, duration):
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except:
            messagebox.showerror("Ошибка", "Неверный формат даты")
            return False

        try:
            if float(duration) <= 0:
                raise ValueError
        except:
            messagebox.showerror("Ошибка", "Длительность должна быть положительным числом")
            return False

        return True

    def add_training(self):
        date = self.date_entry.get()
        ttype = self.type_entry.get()
        duration = self.duration_entry.get()

        if not self.validate(date, duration):
            return

        record = {"date": date, "type": ttype, "duration": float(duration)}
        self.data.append(record)
        self.save_data()
        self.refresh_table(self.data)

    def apply_filter(self):
        f_type = self.filter_type.get().lower()
        f_date = self.filter_date.get()

        filtered = self.data
        if f_type:
            filtered = [d for d in filtered if f_type in d["type"].lower()]
        if f_date:
            filtered = [d for d in filtered if d["date"] == f_date]

        self.refresh_table(filtered)

    def refresh_table(self, data):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for d in data:
            self.tree.insert("", "end", values=(d["date"], d["type"], d["duration"]))

    def save_data(self):
        with open(DATA_FILE, "w") as f:
            json.dump(self.data, f, indent=4)

    def load_data(self):
        try:
            with open(DATA_FILE, "r") as f:
                self.data = json.load(f)
        except:
            self.data = []

if __name__ == "__main__":
    root = tk.Tk()
    app = TrainingPlanner(root)
    root.mainloop()
