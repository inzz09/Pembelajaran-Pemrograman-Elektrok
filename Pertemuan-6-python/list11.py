my_tuple = (2, 3, 4, [5, 6])

# my_tuple[1] = 8  # Ini akan menghasilkan TypeError karena tuple immutable

# Tapi elemen list di dalam tuple (indeks ke-3, elemen ke-0) bisa diubah
my_tuple[3][0] = 7
print(my_tuple)  # Output: (2, 3, 4, [7, 6])

# Tuple secara keseluruhan bisa ditimpa/diisi ulang dengan variabel baru
my_tuple = ('p', 'y', 't', 'h', 'o', 'n')
print(my_tuple)

# Menghapus seluruh tuple dari memori menggunakan del
del my_tuple