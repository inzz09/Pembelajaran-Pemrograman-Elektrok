print("===== SISTEM SPBU =====")

print("\nPilih Jenis BBM:")
print("1. Pertalite         (Rp10.000/liter)")
print("2. Pertamax          (Rp15.950/liter)")
print("3. Pertamax Turbo    (Rp19.600/liter)")

pilihan = int(input("Masukkan pilihan Anda (1-3): "))

if pilihan == 1:
    harga_perliter = 10000
    jenis_bbm = "Pertalite"
elif pilihan == 2:
    harga_perliter = 15950
    jenis_bbm = "Pertamax"
elif pilihan == 3:
    harga_perliter = 19600
    jenis_bbm = "Pertamax Turbo"
else:
    print("Pilihan tidak valid.")
    exit()

input_nominal = input("\nMasukkan nominal uang yang ingin dibayarkan: Rp")
nominal = int(input_nominal.replace(",", ""))

print("\n===== STRUK PEMBELIAN =====")
print("Jenis BBM: " + jenis_bbm)
print("Harga per liter: Rp" + str(harga_perliter))
print("Nominal uang: Rp" + str(nominal))
print("Jumlah liter yang dibeli: " + str(nominal / harga_perliter) + " liter")
print("===================================")