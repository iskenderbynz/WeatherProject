import requests
import tkinter as tk
import threading

def hava_durumu_getir():
    threading.Thread(target=veri_cek, daemon=True).start()

def emoji_sec(durum):
    durum = durum.lower()
    if "sun" in durum or "güneş" in durum:
        return "☀️"
    if "rain" in durum or "yağmur" in durum:
        return "🌧️"
    if "cloud" in durum or "bulut" in durum:
        return "☁️"
    if "snow" in durum or "kar" in durum:
        return "❄️"
    return "🌡️"

def veri_cek():
    sehir = sehir_entry.get().strip()
    if not sehir:
        return

    durum_label.config(text="⏳ Yükleniyor...")
    temp_label.config(text="")

    url = f"https://wttr.in/{sehir}?format=%t|%C|%h|%w"

    try:
        r = requests.get(url)
        temp, durum, nem, ruzgar = r.text.split("|")
        emoji = emoji_sec(durum)

        sehir_label.config(text=sehir.title())
        temp_label.config(text=temp)
        durum_label.config(text=f"{emoji} {durum}")
        detay_label.config(text=f"💧 Nem: {nem}   🌬️ Rüzgar: {ruzgar}")

    except Exception:
        durum_label.config(text="❌ Veri alınamadı")

# ---- UI ----

root = tk.Tk()
root.title("Hava Durumu")
root.geometry("360x420")
root.configure(bg="#1e293b")
root.resizable(False, False)

# Başlık
tk.Label(
    root,
    text="Hava Durumu",
    font=("Segoe UI", 18, "bold"),
    fg="white",
    bg="#1e293b"
).pack(pady=20)

# Kart
card = tk.Frame(root, bg="white", bd=0)
card.pack(padx=20, pady=10, fill="both", expand=True)

sehir_label = tk.Label(
    card,
    text="Şehir",
    font=("Segoe UI", 16, "bold"),
    bg="white"
)
sehir_label.pack(pady=(20, 5))

temp_label = tk.Label(
    card,
    text="--°C",
    font=("Segoe UI", 42, "bold"),
    fg="#2563eb",
    bg="white"
)
temp_label.pack()

durum_label = tk.Label(
    card,
    text="Durum",
    font=("Segoe UI", 14),
    bg="white"
)
durum_label.pack(pady=5)

detay_label = tk.Label(
    card,
    text="",
    font=("Segoe UI", 11),
    fg="#475569",
    bg="white"
)
detay_label.pack(pady=10)

# Input
sehir_entry = tk.Entry(
    root,
    font=("Segoe UI", 13),
    justify="center"
)
sehir_entry.pack(pady=10)
sehir_entry.insert(0, "İstanbul")

tk.Button(
    root,
    text="Hava Durumunu Getir",
    font=("Segoe UI", 12),
    bg="#2563eb",
    fg="white",
    activebackground="#1d4ed8",
    relief="flat",
    command=hava_durumu_getir
).pack(pady=15)

root.mainloop()
