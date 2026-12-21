# continue, pass, break

# pass -> dia berfungsi sebagai dummy, tidak akan dieksekusi

#angak = 0

#while angak <5:
    #angak += 1

    #if angak == 3:
        #pass # ini tidak dieksekusi
    
    #print(angak)

# continue

angka = 0

print(f"angka sekarang --> {angka}")

while angka < 5:
    angka += 1
    print(f"angka sekarang --> {angka}")  # ini aksi 1
    if angka == 3:
        print("nice")
        continue  # akan membuat loop meloncat ke stap selanjutnya 

    print("hihu") # ini adalah aksi 2

print("nice")