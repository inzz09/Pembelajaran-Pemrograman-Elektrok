my_list = ['p', 'y', 't', 'h', 'o', 'n', ' ', 'n', 'd', 'o']

# remove() menghapus elemen pertama yang cocok dengan nilai yang dicari
my_list.remove('p')
print(my_list)  # Output: ['y', 't', 'h', 'o', 'n', ' ', 'n', 'd', 'o']

# pop(index) menghapus elemen berdasarkan indeks sekaligus mengembalikan nilai tersebut
print(my_list.pop(1))  # Menghapus & mencetak elemen indeks 1 (yaitu 't')

# del menghapus elemen berdasarkan indeks spesifik tanpa mengembalikan nilainya
del my_list[2]
print(my_list)

# clear() mengosongkan seluruh isi list
my_list.clear()
print(my_list)  # Output: []