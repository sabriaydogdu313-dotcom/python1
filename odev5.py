try:
    notu = int(input("Not gir (0-100): "))

    if 0 <= notu <= 100:
        if notu >= 90:
            print("Harf Notu: A")
        elif notu >= 80:
            print("Harf Notu: B")
        elif notu >= 70:
            print("Harf Notu: C")
        elif notu >= 60:
            print("Harf Notu: D")
        else:
            print("Harf Notu: F")
    else:
        print("Not 0-100 arasında olmalı!")
except:
    print("Geçerli bir sayı gir!")