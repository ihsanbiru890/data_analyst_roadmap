# dictionary
# 1
data_mhs = {
    "nama": "muhammad ikhsan",
    "fakultas": "saintek",
    "departemen": "information technology",
    "angkatan": "24"
}

data_mhs["nim"] = "240705154"

for key, value in data_mhs.items():
    print(f"{key}: {value}")

# 2
mahasiswa = [
    {"nama": "muhammad ikhsan", "nim": "240705154", "angkatan": "24", "fakultas": "saintek"},
    {"nama": "m. khadavi", "nim": "240705154", "angkatan": "24", "fakultas": "saintek"},
    {"nama": "ferta junindi", "nim": "240705154", "angkatan": "24", "fakultas": "saintek"},
    {"nama": "m. zakky ananda", "nim": "240705154", "angkatan": "24", "fakultas": "hukum"},
    {"nama": "ziaulhaq", "nim": "240705154", "angkatan": "24", "fakultas": "saintek"},
    {"nama": "abrar agusta saputra", "nim": "240705154", "angkatan": "24", "fakultas": "saintek"},
    {"nama": "rahmad sriyanto", "nim": "240705154", "angkatan": "24", "fakultas": "saintek"},
    {"nama": "reval maulidan", "nim": "240705154", "angkatan": "24", "fakultas": "saintek"}
]

for ms in mahasiswa:
    if ms["nama"] == "reval maulidan":
        ms["fakultas"] = "hukum"
        print(f"berhasil mengubah fakultas {ms['nama']}")
        break

for mhs in mahasiswa:
    if mhs["nama"] == "ziaulhaq":
        mahasiswa.remove(mhs)
        print(f"data {mhs['nama']} berhasil dihapus")
        break


for i, mhs in enumerate(mahasiswa, start=1):
    print(f"mahasiswa ke {i}")
    for key, value in mhs.items():
        print(f"{key:<10}: {value}")
    print("-"*20)

mahasiswa_non_saintek = 0

for i, mh in enumerate(mahasiswa, start=1):
    if mh["fakultas"] != "saintek":
        print(f"mahasiswa ke {i} mahasiswa non saintek")
        mahasiswa_non_saintek += 1
        for key, value in mh.items():
            print(f"{key:<10}: {value}")
    
    else:
        print(f"mahasiswa ke {i} mahasiswa saintek")
    print("-"*30)
print(f"jumlah mahasiswa non saintek: {mahasiswa_non_saintek}")
