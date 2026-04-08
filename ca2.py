
metin1 = "python veri bilimi makine öğrenmesi"
metin2 = "python yapay zeka makine öğrenmesi"

kume1 = set(metin1.split())
kume2 = set(metin2.split())

ortak = kume1.intersection(kume2)
print(ortak)