def print_info(arg1, *vartuple):
#    Menampilkan informasi argumen yang diterima
   print("Output is: ")
   print(arg1)
   for var in vartuple:
      print(var)

#   Manggil fungsi dengan argumen
print_info(10)

#   Empat argumen
print_info(70, 60, 50, 40)