data_0 = [1,2]
data_1 = [3,4]

data_list_biasa = [1,2,3,4]

print(f"list biasa = {data_list_biasa}")

list_20 = [data_0, data_1,6,7]

print(f"list 20 = {list_20}")

# contoh penggunaan 

peserta_0 = ["bibi",20,"laki-laki"]
peserta_1 = ["baba",21,"laki-laki"]
peserta_2 = ["bebe",22,"perempuan"]

list_peserta = [peserta_0,peserta_1,peserta_2]

print(f"peserta = {list_peserta}")

for peserta in list_peserta:
    print(f"nama\t: {peserta[0]}")
    print(f"umur\t: {peserta[1]}")
    print(f"gender\t: {peserta[2]}\n")



# dengan reference

list_copy = list_peserta.copy()
print(f"peserta = {list_copy}")

peserta_0[0] = "bubu"
print(f"peserta = {list_copy}")
print(f"peserta = {list_peserta}")
