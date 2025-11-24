# manipulasi list
    # 1D
number = [i for i in range(1, 11)]
print(number)
print(len(number))
print(sum(number))
print(max(number))
print(min(number))

number[1] = 123
print(number)

number.insert(0, 0)
number.append(11)
print(f"insert, append: {number}")

del number[1]
number.pop()
print(f"del.pop: {number}")

for element in number:
    print(element)

for i, col in enumerate(number):
    print(f"data-[{i}] = {col}")

print("\n")
print("-----")
    #2D matrix
matrix = [
        [i for i in range(1, 6)],
        [i for i in range(6, 11)],
        [i for i in range(11, 16)],
        [i for i in range(16, 21)]
        ]

print(matrix)
print(f"len: {len(matrix)}")
total = sum(sum(row) for row in matrix)
print(f"sum: {total}")
print(f"max: {max(matrix)}")
print(f"min: {min(matrix)}")

matrix[0].insert(0, 10)
matrix[2].append(15)
print(f"insert, append: {matrix}")

del matrix[0]
del matrix[1][4]
matrix.pop()
print(f"del, pop: {matrix}")

for row in matrix:
    for col in row:
        print(col, end=" ")
    print()

for i, row in enumerate(matrix):
    for j, col in enumerate(row):
        print(f"data: [{i}][{j}] = {col}")

print("\n")
print("----")

    # 3D cube

cube = [
            [
                [i for i in range(1, 6)],
                [i for i in range(6, 11)]
            ],
            [   [i for i in range(11, 16)],
                [i for i in range(16, 20)]
            ]
        ]
print(cube)
print(f"len: {len(cube)}")
total = sum(sum(sum(row) for row in layer) for layer in cube)
print(f"sum: {total}")
print(f"max: {max(cube)}")
print(f"min: {min(cube)}")

cube[0][0].insert(2, 233)
cube[1][1].append(234)
print(f"insert, append {cube}")

del cube[0][0]
del cube[0][0][1]
cube[1].pop()
print(f"del, pop: {cube}")

for layer in cube:
    for row in layer:
        for col in row:
            print(col, end=" ")
        print()

for i, layer in enumerate(cube):
    for j, row in enumerate(layer):
        for k, col in enumerate(row):
            print(f"data: [{i}][{j}][{k}] = {col}")