# percabangan
    # if-else
from datetime import date as dt

tahun_lahir = int(input("masukkan tahun lahir: "))
hari_ini = dt.today()
umur = hari_ini.year - tahun_lahir

if tahun_lahir >= 2025:
    print(f"{umur} gen ai")
elif tahun_lahir >= 2012:
    print(f"umur: {umur} tahun, gen alpha")
elif tahun_lahir >= 1997:
    print(f"umur: {umur} tahun, gen z")
elif tahun_lahir >= 1945:
    print(f"umur: {umur} tahun, gen milleninals")
elif tahun_lahir >= 1923:
    print(f"umur: {umur} tahun, gen boomers") 

elif tahun_lahir < 1923:
    print("artefak")
    
    # match case
def menu_senjakala(menu):
    match menu:
        case "americano":
            return 10000
        case "sanger":
            return 8000
        case "tea":
            return 5000
        case "greentea":
            return 7000
        case _:
            return None
    
print("welcome to senjakala caffe\nmenu: americano (10k), sanger (8k), tea (5k), green tea (7k)")
menu = input("pilih menu: ").lower()
harga = menu_senjakala(menu)

if harga:
    print(f"Harga pesananmu: Rp{harga:,}")
else:
    print("Pesanan tidak valid")
