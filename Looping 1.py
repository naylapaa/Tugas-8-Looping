# ============================================================
# SOAL 1: Layout Catur menggunakan for statement
# Hitam = ⬛, Putih = ⬜
# ============================================================

print("=" * 40)
print("        PAPAN CATUR 8x8")
print("=" * 40)

for baris in range(8):
    for kolom in range(8):
        if (baris + kolom) % 2 == 0:
            print("⬛", end="")
        else:
            print("⬜", end="")
    print()  # newline setiap akhir baris

print()