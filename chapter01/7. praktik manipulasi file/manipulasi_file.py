# 1 open file
try:
    with open("data.txt", "r") as f:
        isi = f.read()
        print(isi)
    for baris in f:
        if "baris" in baris:
            print(baris)
except FileNotFoundError:
    print("file tidak ditemukan")