students= []
while True:
    name = input("isim(çikiş: q): ").strip()
    if name.lower() == "q":                    
        break
    if not name:
        continue                                     

    raw = input("Not (0-100):").strip()
    if not raw .isdigit():                        
        continue
    grade =int(raw)                                 
    if not (0<= grade <= 100):
        continue
    students.append((name, grade ))
    students_sorted = sorted(students, key=lambda x: x[0])
print("\nİsme göre sıralı liste:")
for name, grade in students_sorted:
    print(name, grade)

max_student = max(students, key=lambda x: x[1])
print("\nEn yüksek not alan:", max_student[0], "-", max_student[1])

min_student = min(students, key=lambda x: x[1])
print("En düşük not alan:", min_student[0], "-", min_student[1])

toplam = sum(grade for name, grade in students)
ortalama = toplam / len(students)
print("Ortalama:", round(ortalama, 2))
