# Operasi 

# index 0(-3) 1(-2) 2(-1)
data = ["dudu","dodo","didi"]

# mengambil data dari list ini
data_0 = data[0]
print(f"data pertama (index 0) = {data_0}")

data_terakhir = data[-1]
print(f"data pertama {data_terakhir}")

data_dida = data[-1]
print(f"data dida = {data_dida}")

# mengambil info jumlah data dalam list
panjang_data = len(data)
print(f"panjang data = {panjang_data}")

# Manipulasi data list

# menambah item pada list sesuai posisi
print(f"data sebelum ditambah = \n{data}")

data.insert(1,"dede")
print(f"data sesudah ditambah = \n{data}")

# menambah diakhir list
data.append("jojo")
print(f"data ditambah lagi = \n{data})")

# menambah list dengan list
data_baru = ["jiji","kiki","lili"]
data.extend(data_baru)
print(f"data gabungan =\n{data}")

# Merubah data
# kita ubah data 2 menjadi xeryy
data[2] = "xeryy"
print(f"data rubah =\n{data}")

# meremove data

data.remove("didi")
print(f"data remove =\n{data}")

# meremove data paling belakang
data.pop()
print(f"data akhir = \n{data}")

print("data akhir")