# ================================
#    Mini Project Analisis (OOP)
# ================================

class TextAnalyzer:
    def __init__(self, text):
        self.text = text

    def word_count(self):
        return len(self.text.split())

    def letter_count(self):
        return sum(len(kata) for kata in self.text.split())

    def longest_word(self):
        kata = self.text.split()
        return max(kata, key=len) if kata else None

    def contains_number(self):
        return any(char.isdigit() for char in self.text)

    def show_result(self):
        print("\n=== HASIL ANALISIS TEKS ===")
        print("Jumlah kata       :", self.word_count())
        print("Jumlah huruf      :", self.letter_count())
        print("Kata terpanjang   :", self.longest_word())
        print("Mengandung angka? :", "Ya" if self.contains_number() else "Tidak")


class NumberAnalyzer:
    def __init__(self, numbers):
        self.numbers = numbers

    def total(self):
        return sum(self.numbers)

    def average(self):
        return self.total() / len(self.numbers)

    def maximum(self):
        return max(self.numbers)

    def minimum(self):
        return min(self.numbers)

    def even_numbers(self):
        return [n for n in self.numbers if n % 2 == 0]

    def odd_numbers(self):
        return [n for n in self.numbers if n % 2 != 0]

    def show_result(self):
        print("\n=== HASIL ANALISIS ANGKA ===")
        print("Total         :", self.total())
        print("Rata-rata     :", self.average())
        print("Nilai maksimum:", self.maximum())
        print("Nilai minimum :", self.minimum())
        print("Angka genap   :", self.even_numbers())
        print("Angka ganjil  :", self.odd_numbers())


class App:
    def menu(self):
        try:
            while True:
                print("\n=== MENU ANALISIS ===")
                print("1. Analisis Teks")
                print("2. Analisis Angka")
                print("3. Keluar")

                pilihan = input("Pilih menu (1-3): ")

                if pilihan == "1":
                    teks = input("Masukkan teks: ")
                    analyzer = TextAnalyzer(teks)
                    analyzer.show_result()

                elif pilihan == "2":
                    data = input("Masukkan angka (pisahkan dengan spasi): ")
                    angka_list = [int(x) for x in data.split()]
                    analyzer = NumberAnalyzer(angka_list)
                    analyzer.show_result()

                elif pilihan == "3":
                    print("Program selesai. Terima kasih!")
                    break

                else:
                    print("Pilihan tidak valid, coba lagi.")
        except KeyboardInterrupt:
            print("program dihentikan")


# Jalankan program
app = App()
app.menu()
