count = 0
total = 0
minimum = None
maximum = None

while True:
    num = int(input("Sayı gir (-1 bitir): "))

    if num == -1:
        break

    count += 1
    total += num

    if minimum is None or num < minimum:
        minimum = num

    if maximum is None or num > maximum:
        maximum = num

if count > 0:
    average = total / count
    print("Adet:", count)
    print("Toplam:", total)
    print("Min:", minimum)
    print("Max:", maximum)
    print("Ortalama:", average)
else:
    print("Sayı girilmedi.")