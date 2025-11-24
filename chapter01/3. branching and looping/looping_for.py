# looping for

    # 1. looping dengan range
for i in range(1, 10, 2): #(start, stop, step)
    print(i)
print("\n")
    
    # 2. looping di string
for i in "ikhsan":
    print(i)
print("\n")

    # 3. looping di dictionary
data_mhs = {
    "nama": "muhammad ikhsan",
    "jurusan": "teknologi informasi",
    "angkatan": "24"
}

for key, value in data_mhs.items():
    print(f"{key}: {value}")
print("\n")

    # 4. loop dengan enumerate
hewan = ["kucing", "kuda", "kingkong", "kerbau"]

for index, nama in enumerate(hewan, start=1):
    print(f"ke-{index}: {nama}")
print("\n")

    # 5. nesteed loop
for i in range(3):
    for j in range(2):
        print(f"i:[{i}], j:[{j}]")
print("\n")

    # loop dengan break dan continue
for i in range(5):
    if i == 3:
        break
    print(i)
print("\n")

for i in range(10):
    if i == 5:
        continue
    print(i)
print("\n")