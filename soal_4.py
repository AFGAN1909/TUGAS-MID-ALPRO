# Nama : MUHAMMAD AFGAN.MT
# NIM  : 22615077

antrean = ["Andi", "Budi", "Citra"]
nama_baru = "Dinda"
nama_prioritas = "Eko"

antrean.append(nama_baru)

antrean.insert(0, nama_prioritas)

dilayani = antrean.pop(0)

print("=== PENGELOLA ANTREAN KONSULTASI ===")
print(f"{'Dilayani':<16}: {dilayani}")
print(f"{'Sisa antrean':<16}: {antrean}")
print(f"{'Jumlah tersisa':<16}: {len(antrean)}")
print(f"{'Dua terdepan':<16}: {antrean[:2]}")