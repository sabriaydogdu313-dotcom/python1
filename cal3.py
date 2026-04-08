
metin = "bu bir örnek metindir ve bazı kelimeler yasaklıdır"
yasakli = {"bir", "ve", "bazı"}

filtrelenmis = [kelime for kelime in metin.split() if kelime not in yasakli]

print(" ".join(filtrelenmis))