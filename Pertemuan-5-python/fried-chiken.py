print("GEROBAK FRIED CHICKEN")
print("==============================")

banyak_jenis = int(input("Banyak jenis: "))

# List untuk menyimpan semua data pembelian agar bisa dicetak dalam bentuk tabel
data_pembelian = []
jumlah_bayar_total = 0

for i in range(banyak_jenis):
    print(f"\nJenis Ke - {i + 1}")
    kode = input("Kode Potong [D/P/S]: ").upper()
    banyak_beli = int(input("Banyak Potong: "))

    if kode == "D":
        jenis = "Dada"
        harga = 2500
    elif kode == "P":
        jenis = "Paha"
        harga = 2000
    elif kode == "S":
        jenis = "Sayap"
        harga = 1500
    else:
        print("Kode potong tidak valid! Silakan ulangi.")
        continue

    jumlah_harga = harga * banyak_beli
    jumlah_bayar_total += jumlah_harga

    # Simpan data ke dalam dictionary lalu masukkan ke list
    data_pembelian.append({
        "jenis": jenis,
        "harga": harga,
        "banyak": banyak_beli,
        "jumlah": jumlah_harga
    })

# Perhitungan Pajak dan Total
pajak = jumlah_bayar_total * 0.10
total_bayar_akhir = jumlah_bayar_total + pajak

# --- LAYAR KELUARAN (TABEL) ---
print("\n" + "=" * 60)
print("                    GEROBAK FRIED CHICKEN")
print("=" * 60)
print(f"{'No.':<5} {'Jenis Potong':<15} {'Harga Satuan':<15} {'Banyak Beli':<15} {'Jumlah Harga':<15}")
print("-" * 60)

for i, item in enumerate(data_pembelian, start=1):
    print(f"{i:<5} {item['jenis']:<15} Rp {item['harga']:<12} {item['banyak']:<15} Rp {item['jumlah']}")

print("-" * 60)
print(f"{'Jumlah Bayar':<45} Rp {jumlah_bayar_total}")
print(f"{'Pajak 10%':<45} Rp {int(pajak)}")
print(f"{'Total Bayar':<45} Rp {int(total_bayar_akhir)}")
print("=" * 60)