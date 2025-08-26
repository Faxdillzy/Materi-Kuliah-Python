array_2d = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# menghapus baris dan kolom
array_2d.pop(1)
for row in array_2d:
    row.pop(1)
print(array_2d)