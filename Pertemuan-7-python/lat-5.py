#   Belajar Pandas
import pandas as pd
# varibel berulang data
list_nim=[]
list_nama=[]
list_uts=[]
list_uas=[]
list_total=[]

ulang=2
for i in range(ulang):
    print ("Data Mahasiswa ke-", str(i+1))
    list_nim.append(input("Masukkan NIM : "))
    list_nama.append(input("Masukkan Nama : "))
    list_uts.append(int(input("Masukkan Nilai UTS : ")))
    list_uas.append(int(input("Masukkan Nilai UAS : ")))

for i in range(ulang):
    list_total.append((list_uas[i] + list_uts[i]) / 2)

tamu = {
    "NIM":list_nim,
    "Nama":list_nama,
    "UTS":list_uts,
    "UAS":list_uas,
    "Rata-Rata":list_total
}

data_tamu=pd.DataFrame(tamu)
# cetak data frame
print("------------------ DAFTAR NILAI MAHASISWA ----------------")
print(data_tamu)
print("----------------------------------------------------------")