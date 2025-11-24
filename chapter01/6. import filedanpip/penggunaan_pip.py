# ============================================
#        FULL MATERI PIP (LENGKAP)
#        BY NADINE UNTUK IHSANBIRU
# ============================================

# 1. APA ITU PIP?
# PIP = Package Installer for Python.
# Digunakan untuk install, update, uninstall library Python.

# 2. CEK VERSI PIP
# pip --version
# python -m pip --version

# 3. INSTALL PACKAGE
# pip install nama_library
# Contoh:
# pip install requests
# pip install numpy
# pip install pandas

# 4. INSTALL VERSI TERTENTU
# pip install numpy==1.24.0

# 5. UPDATE PACKAGE
# pip install --upgrade numpy

# 6. UNINSTALL PACKAGE
# pip uninstall numpy

# 7. LIST SEMUA PACKAGE TERINSTALL
# pip list

# 8. DETAIL PACKAGE
# pip show numpy

# 9. SEARCH PACKAGE (jarang dipakai)
# pip search flask

# ===================================================
#           REQUIREMENTS.TXT (PALING PENTING)
# ===================================================

# Buat file requirements.txt dari semua packages:
# pip freeze > requirements.txt

# Install semua library dari requirements.txt:
# pip install -r requirements.txt

# Contoh isi requirements.txt:
# Django==4.2
# numpy==1.26.0
# pandas==2.1.2
# requests==2.31.0

# ===================================================
#                VIRTUAL ENVIRONMENT
# ===================================================

# 1. Membuat venv
# python -m venv venv

# 2. Aktifkan venv
# Windows:
# venv\Scripts\activate
#
# Mac/Linux:
# source venv/bin/activate

# 3. Matikan venv
# deactivate

# Setelah aktif, semua pip install hanya masuk ke venv:
# pip install flask

# ===================================================
#            INSTALL PACKAGE LOKAL
# ===================================================

# Install library dari folder project sendiri:
# pip install .
# pip install -e .   # (editable mode)

# ===================================================
#            CEK LOKASI LIBRARY
# ===================================================

# pip show numpy

# ===================================================
#      UNINSTALL SEMUA LIBRARY DARI VENV
# ===================================================

# pip freeze | xargs pip uninstall -y

# ===================================================
#       KENAPA HARUS "python -m pip" ?
# ===================================================

# Karena memastikan pip yang dipakai sesuai Python yang aktif.
# Berguna jika laptop punya banyak versi Python.

# Contoh:
# python -m pip install requests

# ===================================================
#             FIX ERROR PIP / PATH
# ===================================================

# python -m ensurepip --default-pip
# python -m pip install --upgrade pip

# ============================================
#         END OF PIP COMPLETE GUIDE
# ============================================
