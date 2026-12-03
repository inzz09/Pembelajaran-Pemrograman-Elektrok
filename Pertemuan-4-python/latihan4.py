kode_baju = input("Masukkan kode baju (SP/AD): ")
ukuran_baju = input("Masukkan ukuran baju (S/M): ")

if kode_baju == "SP" or kode_baju == "sp":
   merk = "Superdry"
   if ukuran_baju == "S" or ukuran_baju == "s":
         harga = 100000
   elif ukuran_baju == "M" or ukuran_baju == "m":
         harga = 150000
   else:
        harga = 0

if kode_baju == "AD" or kode_baju == "ad":
   merk = "ADIDAS"
   if ukuran_baju == "S" or ukuran_baju == "s":
       harga = 120000
   elif ukuran_baju == "M"  or ukuran_baju == "m":
       harga = 180000
   else:
       harga = 0

print("\n-------------------------------")
print("Merk baju : "+str(merk))
print("Harga baju : Rp.",harga)
print("-------------------------------\n")