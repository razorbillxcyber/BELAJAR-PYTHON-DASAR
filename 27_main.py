# Latihan perulangan membuat segitiga

sisi = 9

# 1. Menggunakan for

# dummy variable
print("awal for")
count = 1
for i in range(sisi):
    print("*"*count)
    count += 1

print("akhir dari for")

# 2. Menggunakan while
print("awal while")
count = 1
while True:
    print("*"*count)
    count += 1

    if count > sisi:
        break

print("\nakhir while")

# 3. hanya ganti saja

print("awal while")
count = 1
while True:
    if count%2:
        # print jika ganjil
        print("*"*count)
        count += 1
    else:
    # akan kembali keatas jika ganjil
        count += 1
        continue

    # akan break jika count melebihi sisi
    if count > sisi:
        break

print("akhir while")

# 4. hanya ganjil saja
print("awal while")
count = 1
spasi = int(sisi/2)
print(sisi)
while True:
    if count%2:
        # print jika ganjil
        print(" "*spasi,"+"*count)
        spasi -= 1
        count += 1
    else:
    # akan kembali keatas jika ganjil
        count += 1
        continue

    # akan break jika count melebihi sisi
    if count > sisi:
        break

print("akhir while")


# 5. PR ketupat

print("awal while")
count = 1
spasi = int(sisi/2)
print(sisi)
while True:
    if count%2:
        # print jika ganjil
        print(" "*spasi,"+"*count)
        spasi -= 1
        count += 1
    else:
    # akan kembali keatas jika ganjil
        count += 1
        continue

    # akan break jika count melebihi sisi
    if count > sisi:
        break

print(" ++++++++")
print("  +++++++")
print("   +++++")
print("    +++")
print("     +")
print("akhir while")


