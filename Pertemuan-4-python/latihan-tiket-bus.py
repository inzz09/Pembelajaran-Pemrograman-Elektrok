# Input Data Pembeli
pembeli = input("Input Nama Pembeli : ")
no_hp = input("Input No. Handphone: ")
jurusan = input("Input Jurusan [SBY/BL/LMP] : ")


# Proses Pemilihan Jurusan dan Harga
if jurusan == "SBY" or jurusan == "sby":
    namajurusan = "Surabaya"
    harga = 300000
elif jurusan == "BL" or jurusan == "bl":
    namajurusan = "Bali"
    harga = 350000
else :
    namajurusan = "Lampung"
    harga = 500000

# Input Jumlah Beli
jumlah = int(input("Masukkan Jumlah Beli : "))

# Proses Perhitungan Potongan (Jika jumlah beli >= 3 diskon 10%)
if jumlah >= 3:
    potongan = (jumlah * harga) * 0.1
else:
    potongan = 0

# Total Bayar
total = (jumlah * harga) - potongan

# Cetak Hasil
print("---------------------------------")
print("---- PENJUALAN TIKET BUS XYZ ----")
print("---------------------------------\n")
print("Nama Pembeli                  : " + str(pembeli))
print("No. Handphone                 : " + str(no_hp))
print("Kode Jurusan yang dipilih     : " + str(jurusan))
print("Nama Kota Tujuan              : " + str(namajurusan))
print("Harga                         :", harga)
print("Jumlah Beli                   :", jumlah)
print("---------------------------------")
print("Potongan yang didapat         :", potongan)
print("Total Bayar                   :", total)

# Pembayaran
ubay = int(input("Masukkan Uang Bayar: "))
uangkembali = ubay - total
print("Uang Kembali                  :", uangkembali)