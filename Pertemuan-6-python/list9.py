alfabet = ['a', 'b', 'd', 'f', 'e', 'c', 'h', 'g', 'j', 'i']

# sort() mengurutkan elemen dari terkecil ke terbesar (ascending)
alfabet.sort()
print(alfabet)  # Output: ['a', 'b', 'c', ..., 'j']

# sort(reverse=True) mengurutkan dari terbesar ke terkecil (descending)
alfabet.sort(reverse=True)
print(alfabet)  # Output: ['j', 'i', 'h', ..., 'a']

# reverse() membalik urutan elemen apa adanya tanpa proses sorting
alfabet.reverse()
print(alfabet)