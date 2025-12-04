import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import random
from datetime import date
import os

MOOD_QUOTES = {
    "Senang": [
        "Kebahagiaan adalah ketika hati berhenti menuntut dan mulai menerima. — Pramoedya Ananta Toer",
        "Sometimes joy is not loud—it's quiet, soft, and just enough. — Morgan Harper Nichols", 
        "Bahagia itu sederhana: ketika kamu berhenti membandingkan hidupmu dengan orang lain. — Najwa Shihab",
        "Joy grows when you allow yourself to feel even the smallest light. — Brianna Wiest",
        "Bahagia bukan soal sempurna, tapi soal merasa cukup. — Tere Liye",
        "Even a gentle day is still a blessing. — Marie Kondo",
        "Let joy sit with you, even if briefly. — Andrea Hirata"
    ],
    "Sedih": [
        "Air mata adalah cara hati berbicara ketika kata-kata tidak sanggup lagi. — Chairil Anwar",
        "You don't have to be strong all the time. — Rupi Kaur",
        "Kesedihan bukan musuh; ia adalah guru yang paling jujur. — Ayu Utami",
        "Even broken hearts keep beating. — Lang Leav",
        "Tidak apa-apa retak, di sanalah cahaya masuk. — Leonard Cohen",
        "Sadness shapes us in ways joy never could. — Haruki Murakami",
        "Even in pain, you are becoming. — Violet Evergarden — *Violet Evergarden*"
    ],
    "Capek": [
        "Lelah bukan berarti kalah; itu berarti kamu sudah terlalu lama berdiri. — Najwa Shihab",
        "Rest. Your soul is asking for oxygen. — Brianna Wiest",
        "Kadang berhenti sejenak adalah cara terbaik untuk mulai lagi. — Merry Riana",
        "It's okay to lay down the weight for a moment. — James Clear",
        "Capekmu valid. Jangan merasa bersalah untuk rehat. — Dee Lestari",
        "Even warriors sit down and breathe. — Aloy — *Horizon Zero Dawn*",
        "A pause is not failure. — Sam Porter Bridges — *Death Stranding*"
    ],
    "Overthinking": [
        "Not everything you think is true. — Mark Manson",
        "Kamu terlalu keras pada dirimu sendiri. — Gita Savitri",
        "Let your thoughts settle like dust; clarity comes afterward. — Brianna Wiest",
        "Anything you cannot control is not your responsibility. — James Clear",
        "Sometimes your mind is loud because your heart is tired. — Morgan Harper Nichols",
        "Even silence inside the mind is a journey. — Ayanokoji — *Classroom of the Elite*",
        "Don’t drown in thoughts that never happened. — Haruki Murakami"
    ],
    "Malas": [
        "Start small. Tiny progress still counts. — James Clear",
        "Keraguan membunuh lebih banyak mimpi daripada kegagalan. — Sujiwo Tejo",
        "You don't need to feel ready to begin. — Mel Robbins",
        "Mulai sedikit saja, nanti semangat menyusul. — Bong Chandra",
        "Disiplin mengalahkan motivasi. — Ippho Santosa",
        "If you can't run, walk. If you can't walk, crawl. Just move. — Arthur Morgan — *Red Dead Redemption 2*",
        "One action beats a thousand intentions. — Jocko Willink"
    ],
    "Semangat": [
        "Courage doesn’t mean you don’t feel fear; it means you keep going anyway. — Nadiem Makarim",
        "Jangan berhenti sebelum bangga. — Merry Riana",
        "The world breaks everyone, but afterward, some are stronger in the broken places. — Ernest Hemingway",
        "Yang kuat bukan yang tidak jatuh, tapi yang selalu bangkit. — Tere Liye",
        "Pain is temporary, but growth is permanent. — Booker DeWitt — *Bioshock Infinite*",
        "Move forward… even if it's barely an inch. — Thorfinn — *Vinland Saga*",
        "Your story isn’t done yet. — Jesse Faden — *Control*"
    ],
    "Cemas": [
        "Tenang… kamu aman sekarang. — Najwa Shihab",
        "Anxiety lies. Remember that. — Mark Manson",
        "Let your breath lead you home. — Kunto Aji",
        "Fear only grows if you avoid it. Walk toward it gently. — Brianna Wiest",
        "Kecemasanmu bukan akhir; itu tanda kamu sedang mencari ketenangan. — Habib Jafar",
        "I survived yesterday. I can survive today. — Ellie Williams — *The Last of Us*",
        "Breathe. The moment won’t last forever. — Lara Croft — *Tomb Raider*"
    ],
    "Kesepian": [
        "Kesepian tidak selalu buruk; kadang ia mengembalikanmu pada dirimu sendiri. — Dee Lestari",
        "Solitude is not emptiness; it is clarity. — Carl Jung",
        "It's okay to not have anyone; sometimes healing needs silence. — Rupi Kaur",
        "Tidak ada yang salah dengan sendiri; itu ruang untuk tumbuh. — Sujiwo Tejo",
        "Loneliness teaches strength. — Sherlock Holmes — *Sherlock Holmes*",
        "Even in silence, you are becoming someone new. — Senua — *Hellblade*",
        "Sepi hanyalah tempat singgah, bukan rumahmu. — Andrea Hirata"
    ],
    "Bingung": [
        "Confusion is a sign of growth. — Mark Manson",
        "Tidak apa-apa belum tahu harus bagaimana. — Najwa Shihab",
        "Every answer comes after stillness. — Brianna Wiest",
        "Bingung adalah bukti bahwa kamu sedang membuka pintu baru. — Tere Liye",
        "The fog always clears. Walk anyway. — Geralt of Rivia — *The Witcher*",
        "Even the wrong paths lead somewhere. — Joel Miller — *The Last of Us*",
        "Diam sebentar; arah akan muncul. — Andrea Hirata"
    ],
    "Tertekan": [
        "You are allowed to break before you bloom. — Rupi Kaur",
        "Beban yang tidak dibagi terasa dua kali lipat. — Habib Jafar",
        "Even pressure shapes diamonds. — James Clear",
        "Tidak semua hari harus dimenangkan; ada hari yang cukup dijalani. — Merry Riana",
        "Your darkest moments build your strongest self. — Max Payne — *Max Payne*",
        "Some storms exist to clear your path. — Alan Wake — *Alan Wake*",
        "Kamu sudah melewati hal buruk sebelumnya—yang ini pun akan lewat. — Tere Liye"
    ],
    "Merasa tidak cukup": [
        "You are enough. Even when you don't feel like it. — Brené Brown",
        "Kamu tidak kurang; kamu hanya lupa melihat dirimu sendiri. — Dee Lestari",
        "The mirror doesn’t show your worth. — Violet Evergarden — *Violet Evergarden*",
        "Self-worth isn't measured by productivity. — Brianna Wiest",
        "Your existence is already a miracle. — Carl Jung",
        "You don’t need to prove your value to anyone. — Katniss Everdeen — *The Hunger Games*",
        "Stop shrinking yourself to fit places you’ve outgrown. — Najwa Shihab"
    ],
    "Butuh penyemangat": [
        "You survived what should’ve broken you. — Morgan Harper Nichols",
        "Jika dunia tak membuka pintu, buat pintumu sendiri. — Merry Riana",
        "Bangkit bukan soal waktu, tapi soal nyali. — Habib Jafar",
        "You are stronger than the story in your head. — James Clear",
        "Courage isn't loud; it's the quiet whisper that says 'try again tomorrow.' — Arthur Morgan — *RDR2*",
        "Stand tall, even if you shake. — Sam Porter Bridges — *Death Stranding*",
        "When everything falls apart, rebuild with what remains. — Guts — *Berserk*"
    ],
    "Random": [
        "Ketika tubuh kita menderita, jiwa kita bangkit. — Benedetta",
        "Monsters are real. But so are the ones who fight them. — Alan Wake — *Alan Wake*",
        "Pain shapes people into warriors. — Ellie Williams — *The Last of Us*",
        "If you’re scared, do it scared. — Lara Croft — *Tomb Raider*",
        "A man who gets up is stronger than the man who never fell. — Ippo Makunouchi — *Hajime no Ippo*",
        "Every scar is a page in your survival story. — Senua — *Hellblade*",
        "Even the broken can save the world. — Booker DeWitt — *Bioshock Infinite*"
    ]
}

class QuoteStack:
    def __init__(self, capacity=40):
        self.capacity = capacity
        self._stack = []

    def push(self, item):
        if len(self._stack) >= self.capacity:
            self._stack.pop(0)
        self._stack.append(item)

    def pop(self):
        return self._stack.pop() if self._stack else None

    def all_top_first(self):
        return list(reversed(self._stack))

    def clear(self):
        self._stack.clear()

class QuoteSystem:
    def __init__(self, mood_db):
        self.db = mood_db
        self.stack = QuoteStack()
        self.daily_file = "last_daily.txt"
        self.daily_date = None
        self.daily_quote = None
        self._load_daily()

    def _load_daily(self):
        if os.path.exists(self.daily_file):
            try:
                with open(self.daily_file, "r", encoding="utf-8") as f:
                    lines = f.read().splitlines()
                    if len(lines) >= 2:
                        self.daily_date = lines[0].strip()
                        self.daily_quote = lines[1].strip()
            except:
                self.daily_date = None
                self.daily_quote = None

    def _save_daily(self):
        try:
            with open(self.daily_file, "w", encoding="utf-8") as f:
                f.write(str(date.today()) + "\n" + (self.daily_quote))
        except:
            pass

    def get_daily_quote(self):
        today = str(date.today())
        if self.daily_date != today or not self.daily_quote:
            pool = [q for quotes in self.db.values() for q in quotes]
            self.daily_quote = random.choice(pool)
            self.daily_date = today
            self._save_daily()
        return self.daily_quote

    def get_quote_by_mood(self, mood):
        if mood not in self.db:
            mood = "Random"
        pool = self.db[mood]
        quote = random.choice(pool)
        self.stack.push((mood, quote))
        return quote

    def get_history(self):
        return self.stack.all_top_first()

    def pop_history(self):
        return self.stack.pop()

    def clear_history(self):
        self.stack.clear()

class MotivationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Daily Motivation")
        self.root.geometry("920x620")
        self.root.resizable(False, False)

        self.system = QuoteSystem(MOOD_QUOTES)

        self.canvas = tk.Canvas(root, width=920, height=620, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self._draw_gradient()

        title = tk.Label(root, text="Daily Motivation", font=("Helvetica", 26, "bold"), bg=None, fg="#3b2b33")
        subtitle = tk.Label(root, text="A little spark for how you feel today", font=("Helvetica", 11), bg=None, fg="#5a3a4a")
        self.canvas.create_window(460, 55, window=title)
        self.canvas.create_window(460, 90, window=subtitle)

        self.moods = list(MOOD_QUOTES.keys())
        if "Random" not in self.moods:
            self.moods.append("Random")
        self.mood_var = tk.StringVar(value="Random")

        style = ttk.Style()
        try:
            style.theme_use('clam')
        except:
            pass
        style.configure("TCombobox", fieldbackground="#FFEFE6", background="#FFEFE6")

        self.mood_combo = ttk.Combobox(root, values=self.moods, textvariable=self.mood_var, state="readonly", width=30, justify="center")
        self.canvas.create_window(460, 150, window=self.mood_combo)

        gen_btn = tk.Button(root, text="Give me a quote ✨", command=self.on_generate, bg="#FFBFAE", fg="#5a2b3b", bd=0, padx=18, pady=8, font=("Helvetica", 11, "bold"), activebackground="#FFD9C9")
        self.canvas.create_window(460, 200, window=gen_btn)

        self._create_quote_card()

        daily_btn = tk.Button(root, text="Daily Motivation", command=self.show_daily, bg="#FFE9A9", fg="#4b2b2b", bd=0, padx=8, pady=6)
        hist_btn = tk.Button(root, text="View History", command=self.open_history, bg="#FFD1E0", fg="#4b2b2b", bd=0, padx=8, pady=6)
        export_btn = tk.Button(root, text="Export History", command=self.export_history, bg="#F2D7FF", fg="#4b2b2b", bd=0, padx=8, pady=6)

        self.canvas.create_window(300, 540, window=daily_btn)
        self.canvas.create_window(460, 540, window=hist_btn)
        self.canvas.create_window(620, 540, window=export_btn)

        self._set_quote_text("Welcome — pick how you feel and I'll find a line for you. — System")
        daily = self.system.get_daily_quote()
        self.daily_label = tk.Label(root, text=f"Daily: {daily}", font=("Helvetica", 9), bg=None, fg="#6a4b4f")
        self.canvas.create_window(460, 480, window=self.daily_label)

    def _draw_gradient(self):
        w, h = 920, 620
        colors = ["#BEE7FF", "#FFD9E0", "#FFE9A9", "#FFF7ED"]  # top -> bottom
        steps = 140
        for i in range(steps):
            t = i / (steps - 1)
            if t < 0.33:
                c1, c2 = colors[0], colors[1]; lt = t / 0.33
            elif t < 0.66:
                c1, c2 = colors[1], colors[2]; lt = (t - 0.33) / 0.33
            else:
                c1, c2 = colors[2], colors[3]; lt = (t - 0.66) / 0.34
            color = self._lerp(c1, c2, lt)
            y0 = int((h / steps) * i); y1 = int((h / steps) * (i + 1))
            self.canvas.create_rectangle(0, y0, w, y1, fill=color, outline=color)

    @staticmethod
    def _lerp(c1, c2, t):
        def to_rgb(hexc):
            return (int(hexc[1:3], 16), int(hexc[3:5], 16), int(hexc[5:7], 16))
        def to_hex(r, g, b):
            return f"#{r:02x}{g:02x}{b:02x}"
        a = to_rgb(c1); b = to_rgb(c2)
        r = round(a[0] + (b[0] - a[0]) * t)
        g = round(a[1] + (b[1] - a[1]) * t)
        bl = round(a[2] + (b[2] - a[2]) * t)
        return to_hex(r, g, bl)

    def _create_quote_card(self):
        x0, y0, x1, y1 = 110, 240, 810, 430
        self.canvas.create_rectangle(x0 + 6, y0 + 6, x1 + 6, y1 + 6, fill="#e9dfe1", outline="")
        self.canvas.create_rectangle(x0, y0, x1, y1, fill="white", outline="")
        frame = tk.Frame(self.root, bg="white", width=(x1 - x0 - 10), height=(y1 - y0 - 10))
        frame.pack_propagate(False)
        self.quote_label = tk.Label(frame, text="", wraplength=660, justify="center", font=("Georgia", 14, "italic"), bg="white", fg="#4b2b3b")
        self.quote_label.pack(expand=True, padx=18, pady=12)
        self.canvas.create_window((x0 + x1)//2, (y0 + y1)//2, window=frame)

    def _set_quote_text(self, txt):
        self.quote_label.config(text=txt)

    def on_generate(self):
        mood = self.mood_var.get() or "Random"
        q = self.system.get_quote_by_mood(mood)
        self._set_quote_text(q)
        self.daily_label.config(text=f"Daily: {self.system.daily_quote}")

    def show_daily(self):
        dq = self.system.get_daily_quote()
        messagebox.showinfo("Daily Motivation", dq)

    def open_history(self):
        hist = self.system.get_history()
        top = tk.Toplevel(self.root)
        top.title("Riwayat Motivasi")
        top.geometry("620x480")
        top.resizable(False, False)
        canvas = tk.Canvas(top, width=620, height=480, bg="#fff7ed", highlightthickness=0)
        canvas.pack(fill="both", expand=True)
        title = tk.Label(top, text="Riwayat", font=("Helvetica", 12, "bold"), bg=None, fg="#5a3a4a")
        canvas.create_window(310, 30, window=title)
        lb = tk.Listbox(top, width=80, height=18, bg="#fff5f0", fg="#3b2b33", bd=0)
        lb_font = ("Helvetica", 10)
        lb.config(font=lb_font)
        canvas.create_window(310, 240, window=lb)
        if not hist:
            lb.insert(tk.END, "Belum ada riwayat. Generate dulu ya :)")
        else:
            for idx, (src, q) in enumerate(hist, start=1):
                lb.insert(tk.END, f"{idx}. [{src}] {q}")

        def pop_last():
            popped = self.system.pop_history()
            if popped:
                messagebox.showinfo("Dihapus", f"Dihapus: [{popped[0]}] {popped[1]}")
                top.destroy()
                self.open_history()
            else:
                messagebox.showwarning("Kosong", "Riwayat kosong.")

        def clear_all():
            if messagebox.askyesno("Konfirmasi", "Hapus semua riwayat?"):
                self.system.clear_history()
                messagebox.showinfo("Terhapus", "Riwayat dihapus.")
                top.destroy()

        btn_pop = tk.Button(top, text="Pop Last", command=pop_last, bg="#FFD9C9", bd=0)
        btn_clear = tk.Button(top, text="Clear All", command=clear_all, bg="#F2D7FF", bd=0)
        btn_close = tk.Button(top, text="Close", command=top.destroy, bg="#FFE9A9", bd=0)
        canvas.create_window(180, 430, window=btn_pop)
        canvas.create_window(310, 430, window=btn_clear)
        canvas.create_window(440, 430, window=btn_close)

    def export_history(self):
        hist = self.system.get_history()
        if not hist:
            messagebox.showwarning("Kosong", "Tidak ada riwayat untuk diekspor.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text file","*.txt")], title="Simpan riwayat sebagai...")
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8") as f:
                for idx, (src, q) in enumerate(hist, start=1):
                    f.write(f"{idx}. [{src}] {q}\n")
            messagebox.showinfo("Tersimpan", f"Riwayat disimpan ke {path}")
        except Exception as e:
            messagebox.showerror("Error", f"Gagal menyimpan: {e}")

def main():
    root = tk.Tk()
    app = MotivationApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
