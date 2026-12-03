# Perhitungan Gaji Karyawan

# input Data Karyawan
nama = input("Masukkan Nama Karyawan : ")
golongan_jabatan = input("Masukkan Golongan Jabatan Karyawan [1/2/3] : ")
pendidikan = input("Masukkan Pendidikan Karyawan [SMA/D1/D3/S1] : ")
jumlah_jam_kerja = int(input("Masukkan Jumlah Jam Kerja Karyawan : "))

# Proses Perhitungan Gaji Pokok Berdasarkan Golongan Jabatan
if golongan_jabatan == "1":
    gaji_pokok = 0.05 * 300000
elif golongan_jabatan == "2":
    gaji_pokok = 0.1 * 300000
else:
    gaji_pokok = 0.75 * 300000

# Proses Perhitungan Tunjangan Berdasarkan Pendidikan
if pendidikan == "SMA" or pendidikan == "sma":
    tunjangan = 0.025 * 300000
elif pendidikan == "D1" or pendidikan == "d1":
    tunjangan = 0.05 * 300000   
elif pendidikan == "D3" or pendidikan == "d3":
    tunjangan = 0.2 * 300000  
else:
    tunjangan = 0.3 * 300000

# Proses Perhitungan Lembur Berdasarkan Jumlah Jam Kerja
if jumlah_jam_kerja > 8:
    jam_lembur = jumlah_jam_kerja - 8
    gaji_lembur = jam_lembur * 3500
else:
    gaji_lembur = 0

# Proses Perhitungan Gaji Total
gaji_total = gaji_pokok + tunjangan + gaji_lembur

# Cetak Hasil
print("\n--- PERHITUNGAN GAJI KARYAWAN ---")
print("Karyawan Yang Bernama                  : " + str(nama))
print("Honor Yang Diterima")
print("\tTunjangan Berdasarkan Golongan Jabatan     : Rp.", gaji_pokok)
print("\tTunjangan Berdasarkan Pendidikan      : Rp.", tunjangan)
print("\tHonor Lembur                   : Rp.", gaji_lembur)
print("\t                     ------------------ +")
print("Gaji Total Karyawan            : Rp.", gaji_total)