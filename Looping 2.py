# ============================================================
# SOAL 2: Program Input Aktivitas ke dalam List
# ============================================================

print("=" * 40)
print("     APLIKASI PENCATAT AKTIVITAS")
print("=" * 40)

# List kosong untuk menyimpan aktivitas
daftar_aktivitas = []

# Input jumlah aktivitas dari user
print("\n📋 Masukkan aktivitas harian Anda.")
jumlah = int(input("Berapa banyak aktivitas yang ingin dimasukkan? "))

# Input aktivitas dan tambahan info — dimasukkan ke list
for i in range(jumlah):
    print(f"\n--- Aktivitas ke-{i+1} ---")
    nama_aktivitas = input("Nama aktivitas       : ")
    waktu           = input("Waktu pelaksanaan    : ")
    lokasi          = input("Lokasi               : ")
    status          = input("Status (selesai/belum): ")

    # Simpan sebagai dictionary dalam list
    aktivitas = {
        "no"        : i + 1,
        "aktivitas" : nama_aktivitas,
        "waktu"     : waktu,
        "lokasi"    : lokasi,
        "status"    : status
    }
    daftar_aktivitas.append(aktivitas)

# Cetak semua aktivitas yang telah diinput
print("\n")
print("=" * 40)
print("      DAFTAR AKTIVITAS ANDA")
print("=" * 40)

for item in daftar_aktivitas:
    print(f"\nNo              : {item['no']}")
    print(f"Aktivitas       : {item['aktivitas']}")
    print(f"Waktu           : {item['waktu']}")
    print(f"Lokasi          : {item['lokasi']}")
    print(f"Status          : {item['status']}")
    print("-" * 40)

print(f"\n✅ Total aktivitas tercatat: {len(daftar_aktivitas)}")