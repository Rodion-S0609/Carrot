import tkinter as tk
from threading import Thread
import time
from PIL import Image, ImageTk

# НАСТРОЙКИ

GROW_TIME = 0.5  # скорость роста

# ПРИЛОЖЕНИЕ

class CarrotGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Морковная ферма")
        self.root.geometry("600x400")

        self.score = 0

        self.grown = [False, False, False]
        self.images = [ImageTk.PhotoImage(Image.open(f"{i}.png")) for i in range(1, 9)]

        # Счётчик
        self.score_label = tk.Label(root, text="Собрано: 0", font=("Arial", 16))
        self.score_label.pack(pady=10)

        # Рамка для морковок
        self.frame = tk.Frame(root)
        self.frame.pack()

        # Грядки
        self.carrot_labels = []
        for i in range(3):
            lbl = tk.Label(self.frame, width=150, height=150, bg="lightgray")
            lbl.grid(row=0, column=i, padx=20)
            lbl.bind("<Button-1>", lambda e, idx=i: self.collect(idx))
            self.carrot_labels.append(lbl)

        # Кнопки
        self.buttons_frame = tk.Frame(root)
        self.buttons_frame.pack(pady=20)

        for i in range(3):
            btn = tk.Button(
                self.buttons_frame,
                text=f"Посадить {i+1}",
                command=lambda idx=i: self.start_growing(idx),
                width=15
            )
            btn.grid(row=0, column=i, padx=10)

    # =========================
    # ПОСАДКА
    # =========================
    def start_growing(self, bed_id):
        self.grown[bed_id] = False
        thread = Thread(target=self.grow_carrot, args=(bed_id,))
        thread.start()

    # =========================
    # РОСТ (ПОТОК)
    # =========================
    def grow_carrot(self, bed_id):
        for img in self.images:
            self.root.after(0, self.update_image, bed_id, img)
            time.sleep(GROW_TIME)

        self.grown[bed_id] = True

    def update_image(self, bed_id, img):
        self.carrot_labels[bed_id].config(image=img)
        self.carrot_labels[bed_id].image = img

    # =========================
    # СБОР
    # =========================
    def collect(self, bed_id):
        if self.grown[bed_id]:
            self.score += 1
            self.score_label.config(text=f"Собрано: {self.score}")

            self.carrot_labels[bed_id].config(image="")
            self.grown[bed_id] = False


# =========================
# ЗАПУСК
# =========================

root = tk.Tk()
app = CarrotGame(root)
root.mainloop()
