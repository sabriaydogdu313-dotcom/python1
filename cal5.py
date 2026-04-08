
veri = {"a": 3, "b": 1, "c": 5, "d": 2}

sirali = sorted(veri.items(), key=lambda x: x[1])

for anahtar, deger in sirali:
    print(anahtar, deger)