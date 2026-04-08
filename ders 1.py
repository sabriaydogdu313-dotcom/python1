max_artis = 0
mevcut_artis = 0

onceki = None

while True:
    sayi = int(input("Bir sayi girin (cikmak için negatif): "))

    if sayi < 0:
        break

    if onceki is not None:
        if sayi > onceki:
            mevcut_artis += 1
        else:
            mevcut_artis = 0

        if mevcut_artis > max_artis:
            max_artis = mevcut_artis

    onceki = sayi

print("Maksimum ardişik artiş sayisi:", max_artis)