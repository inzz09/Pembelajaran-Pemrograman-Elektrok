print("     GEROBAK FRIED CHICKEN")
print("===============================")
print("     Menu Rekomendasi Kami:")
print("-------------------------------")
print("Kode  | Jenis Potong | Harga")
print("-------------------------------")
print("D     | Dada         | Rp 2.500")
print("P     | Paha         | Rp 2.000")
print("S     | Sayap        | Rp 1.500")
print("-------------------------------\n")

banyak_jenis = int(input("Beli Berapa Potong: "))

total_bayar = 0
data_pesanan = []

for i in range(banyak_jenis):
    print("\nPotongan ke-", i + 1)

    kode = input("Kode potong [D/P/S]: ").upper()
    banyak_beli = int(input("Banyak beli: "))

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
        print("Kode potong tidak valid!")
        continue

    jumlah_harga = harga * banyak_beli
    total_bayar += jumlah_harga
    data_pesanan.append([jenis, harga, banyak_beli, jumlah_harga])

    print("Jenis potong :", jenis)
    print("Harga        : Rp", harga)
    print("Banyak beli  :", banyak_beli)
    print("Jumlah harga : Rp", jumlah_harga)

pajak = total_bayar * 10 / 100
total_semua = total_bayar + pajak


print("\n===============================================================")
print("                    GEROBAK FRIED CHICKEN")
print("===============================================================")
print( " No. | Jenis Potong | Harga Satuan | Banyak Beli | Jumlah Harga")
print("---------------------------------------------------------------")
for i in range(banyak_jenis):
    print(f" {i + 1:<3} | {data_pesanan[i][0]:<12} |  Rp {data_pesanan[i][1]:<8} | {data_pesanan[i][2]:<11} | Rp {data_pesanan[i][3]}")
print("---------------------------------------------------------------")
print("                                     Total pembayaran : Rp", total_bayar) 
print("                                     Pajak 10%        : Rp", int(pajak))
print("                                     Total bayar      : Rp", int(total_semua))
print("===============================================================")