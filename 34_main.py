# looping dari list 

# for loop
print("\nfor loop")
kumpulan_angka = [4,3,2,5,6,1]

for angka in kumpulan_angka:
    print(f"angka = {angka}")

peserta = ["mumu","momo","meme","mimi"]

for nama in peserta:
    print(f"nama = {nama}")

# for loop dan range
print("\nfor loop and range")
kumpulan_angka = [10,5,4,2,6,5]

panjang = len(kumpulan_angka)

for i in range(panjang):
    print(f"angka = {kumpulan_angka[i]}")

# while
print("\nwhile loop")
kumpulan_angka = [10,5,4,2,6,5]

panjang = len(kumpulan_angka)
i = 0

while i < panjang:
    print(f"angka = {kumpulan_angka[i]}")
    i += 1

# list comprehension
print("\nList comprehension")
data = ["mama",1,2,3,"mmimi"]

[print(f"data={i}") for i in data]

# enumerate
print("\nEnumerate")
data_list = ["mama",1,2,3,"mmimi"]

for index,data in enumerate(data_list):
    print(f"index = [index], data = {data}")