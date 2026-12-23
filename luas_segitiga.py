# Program menghitung luas segitiga
# Nama : Deni Apriliawan
# NIM  : 2023230012

def hitung_luas(alas, tinggi):
    return 0.5 * alas * tinggi

print("=== KALKULATOR LUAS SEGITIGA (VERSI 2) ===")
print("Dibuat oleh: Deni Apriliawan")

try:
    alas = float(input("Masukkan alas (cm)   : "))
    tinggi = float(input("Masukkan tinggi (cm) : "))
    if alas <= 0 or tinggi <= 0:
        print("Alas dan tinggi harus lebih dari 0.")
    else:
        print("Hasil perhitungan luas segitiga adalah", hitung_luas(alas, tinggi), "cm2")
except ValueError:
    print("Input harus berupa angka.")
