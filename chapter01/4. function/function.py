# function

# 1. fungsi dasar
def sapa():
    print("hello world!")
sapa()

# 2. fungsi aritmatika
def tambah(a, b):
    print(a + b)
tambah(23, 12)

# 3. fungsi dengan return
def hitung_total(harga, jumlah):
    return harga * jumlah
harga_barang = 15000
jumlah_barang = int(input("masukkan jumlah barang: "))
hasil = hitung_total(harga_barang, jumlah_barang)
print(f"total harga: {hasil}")

# 4. parameter default
def sapa(nama="echidna"):
    print(f"halo {nama}")
sapa()
sapa("ikhsan")

# 5. parameter dengan banyak nilai return
def hitung_statistik(data):
    rata_rata = sum(data) / len(data)
    maximal = max(data)
    minimal = min(data)
    return rata_rata, maximal, minimal
nilai = [20, 3100, 410, 590, 99]
rata_rata, maximal, minimal = hitung_statistik(nilai)
print(f"rata2: {rata_rata}, max: {maximal}, min: {minimal}")

# 6. contoh nyata di data analytics
def analisis_penjualan(data):
    hasil = []

    for item in data:
        # Ambil nama dan nilai penjualan
        nama = list(item.keys())[0]
        total = list(item.values())[0]

        # Gaji dan poin dasar
        gaji = 4000000
        poin = 100

        # Penyesuaian poin dan status berdasarkan penjualan
        if total > 1000:
            status = "melebihi target"
            poin += 10
            gaji *= 1.1
        elif 900 <= total <= 1000:
            status = "sesuai target"
            poin += 5
            gaji *= 1
        else:
            status = "tidak memenuhi batas target"
            poin -= 10
            gaji *= 0.9

        hasil.append({
            "nama": nama,
            "total_penjualan": total,
            "status": status,
            "poin": poin,
            "gaji": gaji
        })

    return hasil


    # Data penjualan
penjualan = [
    {"ikhsan": 1002},
    {"zia": 30},
    {"abrar": 478},
    {"khadafi": 900}
]

    # Jalankan fungsi
hasil_analisis = analisis_penjualan(penjualan)

    # Tampilkan hasil
for h in hasil_analisis:
    print(f"Nama: {h['nama']}, Total: {h['total_penjualan']}, Status: {h['status']}, "
        f"Poin: {h['poin']}, Gaji: Rp{h['gaji']:,.0f}")

# 7. fungsi anonymous (lambda function)
    # contoh pakai fungsi biasa 
def kuadrat(x):
    return x**2
    # contoh pakai fungsi anonymous (lambda function)
kuadrat_lambda = lambda x: x**2
print(kuadrat(4))
print(kuadrat_lambda(4))