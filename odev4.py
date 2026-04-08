import random

sayi = random.randint(1, 100)

while True:
    try:
        tahmin = int(input("1-100 arası bir sayı tahmin et: "))

        if tahmin < sayi:
            print("Daha büyük bir sayı dene.")
        elif tahmin > sayi:
            print("Daha küçük bir sayı dene.")
        else:
            print("Tebrikler! Doğru tahmin 🎉")
            break
    except:
        print("Lütfen geçerli bir sayı gir!")