def operasi():
    print("1. Luas")
    print("2. Keliling")

def luas_bs():
    s = int(input("Masukkan panjang sisi: "))
    print("Luas Bujur Sangkar:", s*s, "cm2")

def kel_bs():
    s = int(input("Masukkan panjang sisi: "))
    print("Keliling Bujur Sangkar:", 4*s, "cm")

def luas_pp():
    p = int(input("Masukkan panjang: "))
    l = int(input("Masukkan lebar: "))
    print("Luas Persegi Panjang:", p*l, "cm2")

def kel_pp():
    p = int(input("Masukkan panjang: "))
    l = int(input("Masukkan lebar: "))
    print("Keliling Persegi Panjang:", 2*(p+l), "cm")

def luas_s():
    a = int(input("Masukkan alas: "))
    t = int(input("Masukkan tinggi: "))
    print("Luas Segitiga:", a*t/2, "cm2")

def kel_s():
    s1 = int(input("Sisi 1: "))
    s2 = int(input("Sisi 2: "))
    s3 = int(input("Sisi 3: "))
    print("Keliling Segitiga:", s1+s2+s3, "cm")

def luas_o():
    r = int(input("Masukkan jari-jari: "))
    print("Luas Lingkaran:", 3.14*r*r, "cm2")

def kel_o():
    r = int(input("Masukkan jari-jari: "))
    print("Keliling Lingkaran:", 2*3.14*r, "cm")

def luas_jjg():
    a = int(input("Masukkan alas: "))
    t = int(input("Masukkan tinggi: "))
    print("Luas Jajargenjang:", a*t, "cm2")

def kel_jjg():
    a = int(input("Masukkan alas: "))
    b = int(input("Masukkan sisi miring: "))
    print("Keliling Jajargenjang:", 2*(a+b), "cm")


bangun = ["Bujur Sangkar", 
        "Persegi Panjang", 
        "Segitiga", 
        "Lingkaran", 
        "Jajargenjang"]

ulang ="Y"

while ulang == "Y":
    print("\n=== MENU BANGUN DATAR ===")
    for i in range(len(bangun)):
        print(f"{i+1}. {bangun[i]}")

    pilihan = int(input("Pilih menu (1/2/3/4/5): "))


    operasi()
    pilih = int(input("Pilih operasi (1/2): "))

    if pilihan == 1:
        luas_bs() if pilih == 1 else kel_bs()
    elif pilihan == 2:
        luas_pp() if pilih == 1 else kel_pp()
    elif pilihan == 3:
        luas_s() if pilih == 1 else kel_s()
    elif pilihan == 4:
        luas_o() if pilih == 1 else luas_o()
    elif pilihan == 5:
        luas_jjg() if pilih == 1 else kel_jjg()
    else:
        print("Input tidak valid")

    ulang = input ("\nHitung lagi? (Y/T): ").upper()

print("\nTerima kasih telah menggunakan aplikasi Bangun Datar")