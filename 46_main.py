'''Default argument'''

# def fungsi(argument):
# def fungsi(argument = nilai defaultnya):

# Contoh 1
def say_hello(nama = "GAY"):
    '''fungsi dengan default argument'''
    print(f"Hallo {nama}")


say_hello("Asep")
say_hello()

# Contoh 2
def sapa_dia(nama, pesan = "Apa kabar?"):
    '''fungsi dengan satu input biasa, dan satu default argument'''
    print(f"hai {nama}, {pesan}")

sapa_dia("Asep","HAI GAY")
sapa_dia("Usep")

# Contoh 3

def hitung_pangkat(angka, pangkat=2):
    hasil = angka**pangkat
    return hasil

print(hitung_pangkat(2,4))

hasil = hitung_pangkat(pangkat=3, angka=5)
print(hasil)

# Contoh 4


def fungsi(input1=1,input2=2,input3=3,input4=4):
    hasil = input1 + input2 + input3 + input4
    return hasil

print(fungsi())
print(fungsi(input3=10))