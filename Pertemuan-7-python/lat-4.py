# Perkalian dengan matriks
mat1 = [
    [9, 0],
    [3, 6]
]

mat2 = [
    [6, 0],
    [7, 2]
]
mat3 = []
for x in range(0, len(mat1)):
    baris = []
    for y in range(0, len(mat2[0])):
        total = 0
        for z in range(0, len(mat2)):
            total += mat1[x][z] * mat2[z][y]
        baris.append(total)
    mat3.append(baris)

for x in range(0, len(mat3)):
    for y in range(0, len(mat3[0])):
        print(mat3[x][y], end=" ")
    print()