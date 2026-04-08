
from collections import Counter

cumle = "python çok güzel bir dil python öğrenmek çok faydalı python öğren"

kelimeler = cumle.split()
sayac = Counter(kelimeler)

en_sk_3 = sayac.most_common(3)
print(en_sk_3)