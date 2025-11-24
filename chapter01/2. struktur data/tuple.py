# tuple sama seperti list tapi bersifat immutable, tidak dapat manipulasi (ubah, hapus, tambah)

    # tuple 1D

number = (1, 2, 3, 4, 5)

for col in number:
    print(number)

for i, col in enumerate(number):
    print(f"index-[{i}]: {col}")

print("\n-----")
    # tuple 2D
matrix = (
    (1, 2, 3, 4, 5),
    (6, 7, 8, 9, 10)
)
print(matrix)

for row in matrix:
    for col in row:
        print(col, end=" ")
    print()

for i, row in enumerate(matrix):
    for j, col in enumerate(row):
        print(f"index-[{i}][{j}]: {col}")

    # tuple 3D

    cube = (
        (
            (1, 2, 3, 4, 5),
            (6, 7, 8, 9, 10)
        ),
        (
            (11, 12, 13, 14, 15),
            (16, 17, 18, 19, 20)
        )
    )

for layer in cube:
    for row in layer:
        for col in row:
            print(col, end=" ")
        print()