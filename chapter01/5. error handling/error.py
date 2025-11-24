# error handling

'''
struktur error handling

try:
    # kode yang berpotensi error
except:
    # apa yang dilakukan kalau terjadi error

'''
# 4. multiple except
try:
    angka = int(input("Masukkan angka: "))
    hasil = 10 / angka
except ValueError:
    print("Harus angka!")
except ZeroDivisionError:
    print("Tidak bisa bagi 0!")
# 5. else dan finnaly
    # else
try:
    x = int(input("else dan finally> masukkan angka: "))
except ValueError:
    print("masukkan angka intger")
else:
    print(f"angka {x}")
    # finnaly
try:
    f = open("data.txt")
    print(f.read())
except FileNotFoundError:
    print("File tidak ada")
finally:
    print("Done, closing...")

# 6. mengambil pesan error
try:
    x = int("abc")
except ValueError as e:
    print(f"error: {e}")

# 7. membuat error sendiri
def cek_umur(u):
    if u < 0:
        raise ValueError("umur tidak boleh negative")
    return u
'''cek_umur(-3)'''
# 8. studi kasus machine learning pemula
    # kasus 1: baca file data
try:
    import pandas as pd 
    df = pd.read_csv("data_desa_dummy.csv")
    print("file ditemukan")
except FileNotFoundError:
    print("file tidak ditemukan")
    # kasus 2: validasi input user
def input_angka():
    while True:
        try:
            return int(input("validasi input user> masukkan angka: "))
        except ValueError:
            print("harus angka")

def ganjil_genap(angka):
    if angka % 2 == 0:
        return "genap"
    else:
        return "ganjil"

angka = input_angka()
print(f"angka {angka} adalah {ganjil_genap(angka)}")