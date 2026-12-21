# oprator dalam bentuk method

## merubah case dari string

# merubah semua upper case

salam = "bro!"
print("normal = " + salam)
salam = salam.upper()
print("normal = " + salam)

# merubah semua ke lower case
alay = "AnAk LayAnGaN"
print("normal = " + alay)
alay = alay.lower()
print("normal = " + alay)

## pengecekan dengan isX method

# contoh pengecekan lower case
salam = "sist"
apakah_lower = salam.islower()  # hasilnya bool
print(salam + " is lower = " + str(apakah_lower))
apakah_upper = salam.isupper()  # hasilnya bool
print(salam + " is upper = " + str(apakah_upper))

# isalpha() <-- untuk mengecek semua huruf
# isalnum() <-- huruf dan angka
# isdesimal() <-- angka saja
# isspace() <-- spasi, tab, newline \n
# istitle() <-- semua kata dimulai dengan huruf besar 

cek_isalpha = "djarum76".isalpha("djarum76")
print("isalpha = " + str(cek_isalpha))

judul = "Mr Robot"
cek_judul = judul.istitle()  # hasil bool
print(judul + " is title = " + str(cek_judul))

## ngecek komponen  startswith() endswiht() <-- keren
cek_start = "Hidup Jokowi".startswith("Hidup Jokowi")
print("start = " + str(cek_start))

cek_and = "Sayaakan Lawan".endswith("Lawan")
print("end = " + str(cek_and))

## penggabungan komponen join() split()
pisah = ['aku','sayang','kamu']
gabungan = ','.join(pisah)
print(pisah)
print(gabungan)

gabungan = ' '.join(pisah)
print(gabungan)

gabungan = ' ehmm '.join(pisah)
print(gabungan)

gabungan = "akuehmmsayangehmmkamu"
print(gabungan.split('ehmm'))

print(5*"=" + "data" + "="*5)

## alokasi karakter rjust(), ljust(), center()
kanan = "kanan".rjust(10)
print("'"+kanan+"'")

kiri = "kiri".ljust(10)
print("'"+kiri+"'")

tengah = "tengah".center(20,"-")
print("'"+tengah+"'")
 

# kebalikannya -> strip()
tengah = tengah.strip("-")  # menghilangkan tanda -
print("'"+tengah+"'")