## Global dan local scope

nama_global = "dade"   # <- ini variabel global

# akses variable global dalam fungsi
def fungsi():
    print(f"fungsi menampilkan {nama_global}")

fungsi()

# akses variabel global dalam loop
for i in range(0,5):
    print(f"loop {i} - {nama_global}")

# percabangan
if True:
    print(f"if menampilkan {nama_global}")


## Variabel lokal scope

def fungsi2():
    nama_local = "Cecep"  # <-- ini variabel local scope

fungsi()
#print(nama_local)  # tidak bisa dilakukan

## Contoh penggunaan
def say_cecep():
    print(f"hallo {nama}")

nama = "Cecep"
say_cecep()

## Contoh 2: merubah variabel global
angka = 0
name = "Cecep"

def ubah_angka(nilai_baru, nama_baru):
    global angka
    global name
    angka = nilai_baru
    name = nama_baru

print(f"sebelum {angka,nama}")
ubah_angka(10,"Asep")
print(f"sesudah {angka,name}")

## Cintoh 3:
angka = 0

for i in range(0,5):
    angka += i
    angka_dummy = 0

print(angka)
print(angka_dummy)

if True:
    angka = 10
    angka_dummy = 10

print(angka)
print(angka_dummy)