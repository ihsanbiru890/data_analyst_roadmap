# 1. import library bawaan
import math
print(math.sqrt(25))

# 2. import library yang diinstall
import numpy as np #import modul as alias
array1 = np.array([1, 2, 3])
print(array1)

# 3. import file sendiri
import file_sendiri as fi #3&4
print(fi.tambah(3, 9))
# hanya fungsi tertentu di file sendiri
from file_sendiri import sapa
print(sapa("ikhsanbiru"))

# 4. cara python mencari pythonpath
import sys
print("sys:", sys.path)

# 5. import folder (package)
from packcage import function
print(function.sapa("echidna"))

# 6. relative import (dipakai di project besar)
# lihat di folder app/controllers/user.py

# 7. lazy import (mulai import modern)
def hitung(angka):
    import math
    return math.sqrt(angka)
print(f"akar 25: {hitung(25)}")
print(f"akar 100: {hitung(100)}")

# 8. dynamic import (import module saat runtime)
module = __import__("math")
print(module.sqrt(25))

# 9. import file dari luar project (sys.path hack)
import sys
sys.path.append("C:\code\learn\python\data analyst roadmap\chapter01\4. function")
import function 