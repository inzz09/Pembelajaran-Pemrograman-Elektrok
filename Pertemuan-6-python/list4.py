# Misal ada nilai yang salah pada list ganjil
ganjil = [1, 3, 4, 7, 9]

# Mengubah elemen ke-3 (indeks ke-2) dari angka 4 menjadi angka 5
ganjil[2] = 5
print(ganjil)  # Output: [1, 3, 5, 7, 9]

# Mengubah beberapa elemen sekaligus dalam rentang indeks 2 sampai sebelum 5
ganjil[2:5] = [11, 13, 15]
print(ganjil)  # Output: [1, 3, 11, 13, 15]