# Nama : MUHAMMAD AFGAN.MT
# NIM  : 22615077

peserta_awal = ["Eko", "Fani", "Gilang"]
peserta_baru = "Hana"

nama_file = "peserta_praktikum.txt"

teks_awal = "\n".join(peserta_awal) + "\n"

with open(nama_file, "w", encoding="utf-8") as file:
    file.write(teks_awal)

with open(nama_file, "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

with open(nama_file, "r", encoding="utf-8") as file:
    isi = file.read()

print("=== ISI FILE peserta_praktikum.txt ===")
print(isi, end="")