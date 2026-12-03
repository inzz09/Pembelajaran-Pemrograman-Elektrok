# pendaftaran mahasiswa

input_nim = input("Masukkan NIM mahasiswa: ")
input_nama = input("Masukkan nama mahasiswa: ")
input_jurusan = input("Masukkan jurusan mahasiswa: ")

if input_jurusan == "si" or input_jurusan == "SI":
    prodi = "Sistem Informasi"
    biaya = 2400000
elif input_jurusan == "sia" or input_jurusan == "SIA":
    prodi = "Sistem Informasi Akuntansi"
    biaya = 2500000
else:
    print("Jurusan tidak valid. Silakan masukkan jurusan yang benar.")

print("\n--- Data Mahasiswa ---")
print("NIM Mahasiswa: " + str(input_nim))
print("Nama Mahasiswa: " + str(input_nama))
print("Jurusan Mahasiswa: " + str(prodi))
print("Biaya Kuliah: " + str(biaya))