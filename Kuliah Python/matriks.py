matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for row in matrix: # outer loop untuk baris
    for element in row: # inner loop untuk elemen dalam baris
        print(element, end=" ")
    print() # pindah ke baris berikutnya