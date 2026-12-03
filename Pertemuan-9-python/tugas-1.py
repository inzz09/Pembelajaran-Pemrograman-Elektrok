# ==========================================
# PROGRAM SEDERHANA KALKULATOR 
# MENGGUNAKAN FUNGSI PADA PYTHON
# ==========================================

# Fungsi untuk penjumlahan
def tambah(a, b):
    return a + b
# Fungsi untuk pengurangan
def kurang(a, b):
    return a - b
# Fungsi untuk perkalian
def kali(a, b):
    return a * b
# Fungsi untuk pembagian
def bagi(a, b):
    if b == 0:
        return None
    return a / b
# Fungsi untuk menghitung pangkat
def pangkat(a, b):
    return a ** b

# Fungsi untuk menampilkan menu
def tampilkan_menu():
    print("\n===== KALKULATOR PYTHON =====")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Pangkat")
    print("6. Keluar")
# Fungsi utama program
def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-6): ")
        if pilihan == "6":
            print("Terima kasih telah menggunakan program.")
            break
        if pilihan not in ["1", "2", "3", "4", "5"]:
            print("Pilihan tidak valid!")
            continue
        try:
            angka1 = float(input("Masukkan angka pertama: "))
            angka2 = float(input("Masukkan angka kedua: "))

        except ValueError:
            print("Input harus berupa angka!")
            continue

        if pilihan == "1":
            hasil = tambah(angka1, angka2)

        elif pilihan == "2":
            hasil = kurang(angka1, angka2)

        elif pilihan == "3":
            hasil = kali(angka1, angka2)

        elif pilihan == "4":
            hasil = bagi(angka1, angka2)

            if hasil is None:
                print("Error: Tidak dapat membagi dengan nol!")
                continue

        elif pilihan == "5":
            hasil = pangkat(angka1, angka2)

        print("Hasil perhitungan:", hasil)

# Menjalankan program utama
if __name__ == "__main__":
    main()
