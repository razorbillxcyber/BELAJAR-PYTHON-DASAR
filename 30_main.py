data_angka = [1,5,1,4,3,2,4,3,2,3,7,8,9,0]

print(f"data angka = \n{data_angka}")

# count data

jumlah_data_4 = data_angka.count(4)
jumlah_data_3 = data_angka.count(3)

print(f"jumlah data angka 4 = {jumlah_data_4}")
print(f"jumlah data angka 3 = {jumlah_data_3}")

# ambil posisi data (index)

data = ["Tutu","Tata","Titi","Tete"]

print(f"data = {data}")

index_tete = data.index("Tete")
index_tata = data.index("Tata")
print(f"index si tete = {index_tete}")
print(f"index si tete = {index_tata}")

# mengurutkan list
print(f"data angka sebelum sort = \n{data_angka}")
data_angka.sort()
print(f"data angka sort = \n{data_angka}")

print(f"data = {data}")
data.sort()
print(f"data sort = {data}")

# balik liasnya
data_angka.reverse()
data.reverse()
print(f"data di reverse = \n{data_angka} \n{data}")