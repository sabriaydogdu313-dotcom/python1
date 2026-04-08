print("1- Çarpma")
print("2- Bölme")

secim = input("Seçim yap (1/2): ")

try:
    sayi1 = float(input("1. sayıyı gir: "))
    sayi2 = float(input("2. sayıyı gir: "))

    if secim == "1":
        print("Sonuç:", sayi1 * sayi2)

    elif secim == "2":
        if sayi2 == 0:
            print("Bir sayı 0'a bölünemez!")
        else:
            print("Sonuç:", sayi1 / sayi2)

    else:
        print("Geçersiz seçim!")
except:
    print("Hatalı giriş yaptın!")