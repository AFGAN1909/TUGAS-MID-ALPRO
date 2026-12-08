# Nama : MUHAMMAD AFGAN.MT
# NIM  : 22615077

nama = "  bUDI santoso "
nim = "024012"
kelas = " sti-b "

nama = nama.strip().title()
kelas = kelas.strip().upper()

kode = kelas + "-" + nim[-3:]

print("=== KARTU PESERTA ===")
print(f"{'Nama':<7}: {nama}")
print(f"{'NIM':<7}: {nim}")
print(f"{'Kelas':<7}: {kelas}")
print(f"{'Kode':<7}: {kode}")