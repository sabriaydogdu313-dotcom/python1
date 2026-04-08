while True:
    try:
        sayi = int(input("Bir sayı gir: "))
        print("Girdiğin sayının karesi:", sayi ** 2)
        break
    except ValueError:
        print("Hatalı giriş! Lütfen sadece sayı gir ve tekrar dene.")