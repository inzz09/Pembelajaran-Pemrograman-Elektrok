# Membuat tuple kosong
my_tuple = ()

# Tuple dengan 1 elemen wajib menggunakan tanda koma di belakangnya
my_tuple_satu = (1,)

# Tuple berisi integer
my_tuple_int = (1, 2, 3)

# Tuple bersarang (bisa berisi list atau tuple lain di dalamnya)
my_tuple_nested = ("hello", [1, 2, 3], (4, 5, 6))

# Membongkar (unpacking) nilai tuple ke dalam beberapa variabel sekaligus
my_tuple_data = (1, 2, 3)
a, b, c = my_tuple_data
print(a, b, c)  # Output: 1 2 3