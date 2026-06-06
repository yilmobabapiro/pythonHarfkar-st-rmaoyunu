import tkinter as tk
import random

kelimeler = ["python", "bilgisayar", "yapayzeka", "işlemci", "ekran", "klavye"]

puan = 0
hak = 3
kelime = ""


def kelime_karistir(secili_kelime):
    harfler = list(secili_kelime)
    random.shuffle(harfler)
    return "".join(harfler)


def yeni_kelime():
    global kelime, hak

    kelime = random.choice(kelimeler)
    karisik = kelime_karistir(kelime)

    hak = 3

    karisik_label.config(text=karisik)
    hak_label.config(text=f"Kalan Hak: {hak}")
    sonuc_label.config(text="")

    cevap_entry.delete(0, tk.END)
    cevap_entry.config(state="normal")
    kontrol_button.config(state="normal")


def kontrol_et():
    global puan, hak

    tahmin = cevap_entry.get().lower().strip()

    if tahmin == "":
        sonuc_label.config(
            text="Bir tahminde bulun! Bu alan boş bırakılamaz.",
            fg="orange"
        )
        return

    if tahmin == kelime:
        puan += 10
        puan_label.config(text=f"Puan: {puan}")

        sonuc_label.config(
            text="Tebrikler, doğru bildin!",
            fg="green"
        )

        cevap_entry.config(state="disabled")
        kontrol_button.config(state="disabled")

    else:
        hak -= 1
        hak_label.config(text=f"Kalan Hak: {hak}")

        if hak > 0:
            sonuc_label.config(
                text=f"Yanlış tahmin! Tekrar dene. ({hak} hak kaldı)",
                fg="red"
            )
        else:
            sonuc_label.config(
                text=f"Bilemedin. Doğru kelime: {kelime}",
                fg="red"
            )

            cevap_entry.config(state="disabled")
            kontrol_button.config(state="disabled")


# Pencere
pencere = tk.Tk()
pencere.title("Kelime Karıştırma Oyunu")
pencere.geometry("420x420")
pencere.resizable(False, False)
pencere.config(bg="#f4f6f8")

# Başlık
baslik_label = tk.Label(
    pencere,
    text="Kelime Karıştırmaca",
    font=("Arial", 20, "bold"),
    bg="#f4f6f8"
)
baslik_label.pack(pady=10)

# Açıklama
aciklama_label = tk.Label(
    pencere,
    text="Karışık harflerden doğru kelimeyi bul!",
    font=("Arial", 11),
    bg="#f4f6f8"
)
aciklama_label.pack()

# Karışık kelime
karisik_label = tk.Label(
    pencere,
    text="",
    font=("Arial", 18, "bold"),
    bg="#f4f6f8",
    fg="blue"
)
karisik_label.pack(pady=20)

# Giriş kutusu
cevap_entry = tk.Entry(
    pencere,
    font=("Arial", 14),
    justify="center",
    width=22
)
cevap_entry.pack(pady=10)

# Tahmin butonu
kontrol_button = tk.Button(
    pencere,
    text="Tahmin Et",
    width=16,
    command=kontrol_et
)
kontrol_button.pack(pady=5)

# Yeni kelime butonu
yeni_button = tk.Button(
    pencere,
    text="Yeni Kelime",
    width=16,
    command=yeni_kelime
)
yeni_button.pack(pady=5)

# Hak bilgisi
hak_label = tk.Label(
    pencere,
    text="Kalan Hak: 3",
    font=("Arial", 12),
    bg="#f4f6f8"
)
hak_label.pack(pady=10)

# Puan bilgisi
puan_label = tk.Label(
    pencere,
    text="Puan: 0",
    font=("Arial", 12),
    bg="#f4f6f8"
)
puan_label.pack()

# Sonuç etiketi
sonuc_label = tk.Label(
    pencere,
    text="",
    font=("Arial", 12),
    bg="#f4f6f8"
)
sonuc_label.pack(pady=10)

# İlk kelimeyi yükle
yeni_kelime()

pencere.mainloop()