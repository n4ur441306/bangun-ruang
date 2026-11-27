# Dibuat oleh: aulia rahmadani

print("KALKULATOR LUAS BANGUN DATAR")
print("Dibuat oleh: aulia rahmadani")
print("1. Trapesium")
print("2. Persegi Panjang")
print("3. Jajar Genjang")
print("4. Belah Ketupat")

pilih = input("Pilih nomor 1-4: ")

if pilih == "1":
    a = float(input("Sisi atas: "))
    b = float(input("Sisi bawah: "))
    t = float(input("Tinggi: "))
    print("Luas Trapesium:", 0.5 * (a + b) * t)

elif pilih == "2":
    p = float(input("Panjang: "))
    l = float(input("Lebar: "))
    print("Luas Persegi Panjang:", p * l)

elif pilih == "3":
    a = float(input("Alas: "))
    t = float(input("Tinggi: "))
    print("Luas Jajar Genjang:", a * t)

elif pilih == "4":
    d1 = float(input("Diagonal 1: "))
    d2 = float(input("Diagonal 2: "))
    print("Luas Belah Ketupat:", 0.5 * d1 * d2)

print("Terima kasih! - aulia rahmadani")
