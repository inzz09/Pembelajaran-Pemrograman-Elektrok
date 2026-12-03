def sum(arg1, arg2):
    # Menambahkan dua argumen dan mengembalikan hasilnya
    total = arg1 + arg2
    # total = arg1 + arg2
    print("Didalam fungsi nilai total : ", total)
    return total

# pemanggilan fungsi sum
total = sum(10, 20)
print("Di luar fungsi nilai total : ", total)