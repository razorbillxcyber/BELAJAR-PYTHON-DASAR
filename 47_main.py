'''Latihan fungsi'''

import os

# perogram menghitung  luas dan kelilimg persegi panjang

# Membuat header program

#os.system("cls")
#print(f"{'PROGRAM MENGHITUNG LAUS':^40}")
#print(f"{'DAN KELILING PERSEGI PANJANG':^40}")
#print(f"{'-'*40:^40}")

#LANJANG = int(input("Masukan nilai panjang :"))
#EBAR = int(input("Masukan nilai lebar :"))
#P
## Program menghitung luas
#LUAS = PANJANG*LEBAR
#KELILING = 2*(PANJANG+LEBAR)
#
## tampilkan hasilnya
#print(f"hasil perhitungan keliling = {KELILING}")
#print(f"hasil perhitungan luas = {LUAS}")



def header():
    '''fungsi header'''
    os.system("cls")
    print(f"{'PROGRAM MENGHITUNG LAUS':^40}")
    print(f"{'DAN KELILING PERSEGI PANJANG':^40}")
    print(f"{'-'*40:^40}")

## Mengambil input user 
def input_user():
    '''fungsi input user'''
    lebar = int(input("Masukan nilai lebar :"))
    panjang = int(input("Masukan nilai panjang :"))

    return lebar,panjang

def hitung_luas(lebar,panjang):
    '''fungsi luas'''
    return lebar*panjang

def hitung_keliling(lebar,panjang):
     '''fungsi keliling'''
     return 2*(lebar+panjang)

def display(massage,value):
     '''Fungsi display'''
     print(f"hasil perhitungan {massage}, {value}")


# program utamanya
while True:
    header()
    LEBAR,PANJANG = input_user()
    LUAS = hitung_luas(LEBAR,PANJANG)
    KELILING = hitung_keliling(LEBAR,PANJANG)

    display("luas", LUAS)
    display("keliling", KELILING)

    isContinue = input("apakah lanjut (y/n)?")
    if isContinue == "n":
            break

print("Program selesai, terima kasih")