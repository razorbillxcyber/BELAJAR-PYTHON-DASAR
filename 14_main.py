data = "ini adalah string"
print(data)
print(type(data))

# 1.cara membuat string

'''
    1. dengan menggunakan single quote '...'
    2. dengan menggunakan duoble quote "..."
'''

data = 'Menggunakan single quote'
print(data)

data = "Menggunakan duoble quote"
print(data)

print('"hallo, apa kabar?"')
print("'hallo, apa kabar?'")
print("ini adalah hari jum'at")

# 2. Mengunakan tanda \

# membuat tanda ' menjadi string
print('mari shalat jum\'at')
print('g\'day, isn\'t it?')

#backlash
print("c:\\user\\Zeyy")

# tab
print("zeyy\t\t\tobi, semakin jauhan")

# backspace
print("zeyy \bobi, jadi deketan")

# newline
print("baris pertama.\nbaris kedua") # LF --> line feed -> unix, linux
print("baris pertana.\rbaris kedua") # CR --> carriage return -> commodore, acorn, lisp
print("baris pertama.\r\n baris kedua") # CRLF --> line feed carriage return -> dipakai oleh windows

# 3. String literal atau raw

# hati-hati
print('C:\new folder') #akan salah path nya

# menggunakan raw string
print(r'C:\new folder')

# multiline literal string
print("""
Nama : zeyy
Kelas : 10 sd
""")

# multiline literal string dan raw
print(r"""
Nama : zeyy
kelas : 10 sd
Website : www.zeyy.com/newID
""")
