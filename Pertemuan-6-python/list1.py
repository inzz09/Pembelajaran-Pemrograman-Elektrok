# Membuat list dengan berbagai tipe data di dalamnya
my_list = ["I", "love", "python", "programming", 2017]

# Mengakses elemen pertama (indeks 0), output: I
print(my_list[0])

# Mengakses elemen ketiga (indeks 2), output: python
print(my_list[2])

# Contoh list bersarang (list di dalam list)
your_list = ["hello", [1, 2, 3], "python"]

# Mengakses elemen baris ke-2 (indeks 1), kolom ke-1 (indeks 0), output: 1
print(your_list[1][0])

# Mengakses elemen baris ke-2 (indeks 1), kolom ke-3 (indeks 2), output: 3
print(your_list[1][2])

# Mencoba mengakses indeks di luar batas akan menyebabkan IndexError
# my_list[6]  # Error: list index out of range