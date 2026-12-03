my_tuple = (1, 2, 3, 'a', 'b', 'c')

# Menggunakan operator 'in' untuk mengecek apakah nilai ada di dalam tuple
print('3' in my_tuple)   # Output: False (karena '3' string, sedangkan di tuple integer 3)
print('e' in my_tuple)   # Output: False

# Menggunakan operator 'not in'
print('k' not in my_tuple)  # Output: True

# Melakukan iterasi (perulangan) pada tuple menggunakan for
nama = ('Galih', 'Ratna')
for name in nama:
    print('Hi', name)