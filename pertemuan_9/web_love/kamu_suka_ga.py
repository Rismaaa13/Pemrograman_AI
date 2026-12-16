import tkinter as tk
import random
import math
import ctypes

# Aktifkan ketajaman teks & presisi posisi pada layar Windows (High DPI)
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass


class LoveApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Kamu Suka Aku Ngga? ❤️")
        self.root.geometry("900x650")
        self.root.minsize(700, 520)

        # Palet warna estetik (soft rose & red)
        self.bg_color = "#ffe4e6"
        self.card_bg = "#ffffff"
        self.card_border = "#fecdd3"
        self.primary_red = "#e11d48"
        self.hover_red = "#be123c"
        self.text_dark = "#881337"
        self.text_muted = "#9f1239"

        # Canvas utama
        self.canvas = tk.Canvas(
            root, bg=self.bg_color, highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)

        self.particles = []
        self.floating_texts = []
        self.dodge_count = 0
        self.accepted = False
        self.pulse_step = 0

        # Daftar kata godaan acak yang muncul melayang saat tombol kabur
        self.tease_phrases = [
            "Yakin? 😜",
            "Eits, meleset!",
            "Gabisa diklik 😝",
            "Pencet Suka aja!",
            "Jangan nolak dong 🥺",
            "Lariii~ 🏃‍♂️",
            "Suka aja pliss ❤️",
            "Wlee gak kena 😛",
            "Coba lagi yaa~"
        ]

        # 1. Gambar lope background tipis-tipis
        self.bg_hearts = []
        self.init_ambient_hearts()

        # 2. Gambar kotak kartu tengah langsung di Canvas
        self.card_w = 580
        self.card_h = 410
        cx, cy = 450, 325

        self.card_shadow = self.create_round_rect(
            cx - self.card_w // 2 + 6,
            cy - self.card_h // 2 + 8,
            cx + self.card_w // 2 + 6,
            cy + self.card_h // 2 + 8,
            radius=36,
            fill="#fecdd3",
            outline=""
        )
        self.card_box = self.create_round_rect(
            cx - self.card_w // 2,
            cy - self.card_h // 2,
            cx + self.card_w // 2,
            cy + self.card_h // 2,
            radius=36,
            fill=self.card_bg,
            outline=self.card_border,
            width=3
        )

        # Elemen teks di dalam kartu
        self.heart_item = self.canvas.create_text(
            cx, cy - 115,
            text="❤️",
            font=("Segoe UI", 52, "normal"),
            fill=self.primary_red,
            anchor="center",
            justify="center"
        )
        self.title_item = self.canvas.create_text(
            cx, cy - 30,
            text="Kamu suka aku ngga?",
            font=("Segoe UI", 26, "bold"),
            fill=self.text_dark,
            anchor="center",
            justify="center"
        )
        self.sub_item = self.canvas.create_text(
            cx, cy + 22,
            text="Jawab yang jujur yaa, jangan ragu-ragu...",
            font=("Segoe UI", 12, "normal"),
            fill=self.text_muted,
            anchor="center",
            justify="center"
        )

        # 3. Tombol SUKA (ukuran disamakan persis dengan tombol Ngga)
        self.btn_suka = tk.Button(
            self.canvas,
            text="Suka",
            font=("Segoe UI", 14, "bold"),
            bg=self.primary_red,
            fg="white",
            activebackground=self.hover_red,
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            width=10,
            pady=10,
            command=self.on_suka_click
        )
        self.btn_suka.place(x=cx - 90, y=cy + 105, anchor="center")

        # 4. Tombol NGGA (ukuran identik dengan tombol Suka)
        self.btn_ngga = tk.Button(
            self.canvas,
            text="Ngga",
            font=("Segoe UI", 14, "bold"),
            bg=self.primary_red,
            fg="white",
            activebackground=self.hover_red,
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            width=10,
            pady=10,
            command=self.dodge_button
        )
        self.btn_ngga.place(x=cx + 90, y=cy + 105, anchor="center")

        # Event saat kursor mendekati tombol Ngga
        self.btn_ngga.bind("<Enter>", lambda e: self.dodge_button())
        self.btn_ngga.bind("<Motion>", lambda e: self.dodge_button())

        # Event resize
        self.canvas.bind("<Configure>", self.on_resize)

        # Jalankan loop animasi
        self.animate()

    def create_round_rect(self, x1, y1, x2, y2, radius=25, **kwargs):
        points = [
            x1 + radius, y1,
            x1 + radius, y1,
            x2 - radius, y1,
            x2 - radius, y1,
            x2, y1,
            x2, y1 + radius,
            x2, y1 + radius,
            x2, y2 - radius,
            x2, y2 - radius,
            x2, y2,
            x2 - radius, y2,
            x2 - radius, y2,
            x1 + radius, y2,
            x1 + radius, y2,
            x1, y2,
            x1, y2 - radius,
            x1, y2 - radius,
            x1, y1 + radius,
            x1, y1 + radius,
            x1, y1
        ]
        return self.canvas.create_polygon(points, smooth=True, **kwargs)

    def update_round_rect(self, item_id, x1, y1, x2, y2, radius=25):
        points = [
            x1 + radius, y1,
            x1 + radius, y1,
            x2 - radius, y1,
            x2 - radius, y1,
            x2, y1,
            x2, y1 + radius,
            x2, y1 + radius,
            x2, y2 - radius,
            x2, y2 - radius,
            x2, y2,
            x2 - radius, y2,
            x2 - radius, y2,
            x1 + radius, y2,
            x1 + radius, y2,
            x1, y2,
            x1, y2 - radius,
            x1, y2 - radius,
            x1, y1 + radius,
            x1, y1 + radius,
            x1, y1
        ]
        self.canvas.coords(item_id, *points)

    def init_ambient_hearts(self):
        for _ in range(20):
            x = random.randint(20, 880)
            y = random.randint(20, 630)
            size = random.randint(14, 28)
            color = random.choice(["#fecdd3", "#fda4af", "#fbcfe8"])
            item = self.canvas.create_text(
                x, y, text="♥", font=("Segoe UI", size, "normal"), fill=color
            )
            self.bg_hearts.append((item, random.uniform(0.3, 0.8)))

    def on_resize(self, event):
        cx = event.width // 2
        cy = event.height // 2

        self.update_round_rect(
            self.card_shadow,
            cx - self.card_w // 2 + 6,
            cy - self.card_h // 2 + 8,
            cx + self.card_w // 2 + 6,
            cy + self.card_h // 2 + 8,
            radius=36
        )
        self.update_round_rect(
            self.card_box,
            cx - self.card_w // 2,
            cy - self.card_h // 2,
            cx + self.card_w // 2,
            cy + self.card_h // 2,
            radius=36
        )

        self.canvas.coords(self.heart_item, cx, cy - 115)
        self.canvas.coords(self.title_item, cx, cy - 30)
        self.canvas.coords(self.sub_item, cx, cy + 22)

        if self.accepted:
            self.btn_suka.place(x=cx, y=cy + 105, anchor="center")
        else:
            self.btn_suka.place(x=cx - 90, y=cy + 105, anchor="center")
            if self.dodge_count == 0:
                self.btn_ngga.place(x=cx + 90, y=cy + 105, anchor="center")

    def spawn_tease_text(self, x, y):
        phrase = random.choice(self.tease_phrases)
        item = self.canvas.create_text(
            x, y - 10,
            text=phrase,
            font=("Segoe UI", 12, "bold"),
            fill=self.primary_red,
            anchor="center"
        )
        self.floating_texts.append({
            "id": item,
            "x": float(x),
            "y": float(y - 10),
            "vy": -1.4,
            "life": 45
        })

    def dodge_button(self):
        if self.accepted:
            return

        old_x = self.btn_ngga.winfo_x() + (self.btn_ngga.winfo_width() // 2)
        old_y = self.btn_ngga.winfo_y() + (self.btn_ngga.winfo_height() // 2)
        if old_x > 0 and old_y > 0:
            self.spawn_tease_text(old_x, old_y)

        self.dodge_count += 1
        w = max(self.canvas.winfo_width(), 700)
        h = max(self.canvas.winfo_height(), 520)

        margin_x = 100
        margin_y = 60
        new_x = random.randint(margin_x, w - margin_x)
        new_y = random.randint(margin_y, h - margin_y)

        # Pindahkan tombol Ngga tanpa memperbesar tombol Suka
        self.btn_ngga.place(x=new_x, y=new_y, anchor="center")
        self.btn_ngga.lift()

    def on_suka_click(self):
        w = max(self.canvas.winfo_width(), 700)
        h = max(self.canvas.winfo_height(), 520)
        cx, cy = w // 2, h // 2

        if self.accepted:
            self.spawn_burst(50)
            return

        self.accepted = True
        self.btn_ngga.place_forget()

        for t in self.floating_texts:
            self.canvas.delete(t["id"])
        self.floating_texts.clear()

        self.canvas.itemconfig(self.heart_item, text="💖")
        self.canvas.itemconfig(self.title_item, text="Yeay! Aku juga suka kamu ❤️")
        self.canvas.itemconfig(
            self.sub_item,
            text="Makasih udah milih Suka. Hari ini jadi jauh lebih indah!"
        )

        self.btn_suka.config(
            text="Kirim Lope Lagi ❤️",
            font=("Segoe UI", 14, "bold"),
            width=18,
            pady=10
        )
        self.btn_suka.place(x=cx, y=cy + 105, anchor="center")

        self.spawn_burst(75)
        self.continuous_rain()

    def spawn_burst(self, count):
        w = max(self.canvas.winfo_width(), 700)
        h = max(self.canvas.winfo_height(), 520)
        cx, cy = w // 2, h // 2

        red_shades = [
            "#e11d48", "#be123c", "#f43f5e",
            "#dc2626", "#ef4444", "#9f1239", "#fb7185"
        ]

        for _ in range(count):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(4, 15)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed - random.uniform(2, 6)
            size = random.randint(16, 38)
            color = random.choice(red_shades)
            symbol = random.choice(["❤", "♥", "💕", "💗"])

            item = self.canvas.create_text(
                cx, cy, text=symbol, font=("Segoe UI", size, "normal"), fill=color
            )
            self.particles.append({
                "id": item,
                "x": float(cx),
                "y": float(cy),
                "vx": vx,
                "vy": vy,
                "gravity": 0.18,
                "life": random.randint(60, 110),
                "mode": "burst"
            })

    def continuous_rain(self):
        if not self.accepted:
            return

        w = max(self.canvas.winfo_width(), 700)
        h = max(self.canvas.winfo_height(), 520)
        red_shades = [
            "#e11d48", "#be123c", "#f43f5e",
            "#dc2626", "#ef4444", "#fb7185"
        ]

        for _ in range(4):
            x = random.randint(20, w - 20)
            y = h + 20
            size = random.randint(16, 36)
            color = random.choice(red_shades)
            symbol = random.choice(["❤", "♥", "❤️"])

            item = self.canvas.create_text(
                x, y, text=symbol, font=("Segoe UI", size, "normal"), fill=color
            )
            self.particles.append({
                "id": item,
                "x": float(x),
                "y": float(y),
                "vx": random.uniform(-1.2, 1.2),
                "vy": random.uniform(-5.5, -2.5),
                "sway_offset": random.uniform(0, 6.28),
                "life": 180,
                "mode": "float"
            })

        self.root.after(180, self.continuous_rain)

    def animate(self):
        self.pulse_step += 0.12
        pulse_size = int(52 + math.sin(self.pulse_step) * 4)
        self.canvas.itemconfig(
            self.heart_item, font=("Segoe UI", pulse_size, "normal")
        )

        h = max(self.canvas.winfo_height(), 520)
        w = max(self.canvas.winfo_width(), 700)
        for item, speed in self.bg_hearts:
            self.canvas.move(item, 0, -speed)
            coords = self.canvas.coords(item)
            if coords and coords[1] < -20:
                self.canvas.coords(item, random.randint(20, w - 20), h + 20)

        alive_texts = []
        for t in self.floating_texts:
            t["life"] -= 1
            if t["life"] <= 0:
                self.canvas.delete(t["id"])
                continue
            t["y"] += t["vy"]
            self.canvas.coords(t["id"], t["x"], t["y"])
            self.canvas.tag_raise(t["id"])
            alive_texts.append(t)
        self.floating_texts = alive_texts

        alive = []
        for p in self.particles:
            p["life"] -= 1
            if p["life"] <= 0:
                self.canvas.delete(p["id"])
                continue

            if p["mode"] == "burst":
                p["vy"] += p["gravity"]
                p["vx"] *= 0.98
                p["x"] += p["vx"]
                p["y"] += p["vy"]
            else:
                p["sway_offset"] += 0.08
                p["x"] += math.sin(p["sway_offset"]) * 1.3
                p["y"] += p["vy"]

            self.canvas.coords(p["id"], p["x"], p["y"])
            self.canvas.tag_raise(p["id"])
            alive.append(p)

        self.particles = alive
        self.root.after(20, self.animate)


if __name__ == "__main__":
    root = tk.Tk()
    app = LoveApp(root)

    root.lift()
    root.attributes("-topmost", True)
    root.after(300, lambda: root.attributes("-topmost", False))

    root.mainloop()