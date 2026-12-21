# latihan

# Kalkulator Sederhana
print(20*"=")
print("Kalkulator Dederhana")
print(20*"=" + "\n")

angka_1 = float(input("Masukan angka 1 = "))
oprator = input("oprator (+,-,x,/) : ")
angka_2= float(input("Masukan angka 2 = "))

# Percabangannya

if oprator == "+":
    hasil = angka_1 + angka_2
    print(f"hasinya adalah {hasil}")
elif oprator == "-":
    hasil = angka_1 - angka_2
    print(f"hasinya adalah {hasil}")
elif oprator == "*":
    hasil = angka_1 * angka_2
    print(f"hasinya adalah {hasil}")
elif oprator == "/":
    hasil = angka_1 / angka_2 
    print(f"hasinya adalah {hasil}")
else:
    print("makannya yang bener KONTOL")

print("hasil dari program matematika")