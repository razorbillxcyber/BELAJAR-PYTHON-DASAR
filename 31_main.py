## Teknik menduplikat list

a = ["gigi","gaga","gege"]
print(f"a = {a}")

b = a
print(f"b = {b}")

# kita akan merubah dari a

# ini akan mengubah kedua list
a[1] = ("mcheelyn")
b.sort()
print(f"a = {a}")
print(f"b = {b}")

# address dari kedua list a dan b
print(f"address a = {hex(id(a))}")
print(f"address b = {hex(id(b))}")

# menduplikat list dengan copy

print("membuat list c dengan a.copy()")
c = a.copy()

print(f"address a = {hex(id(a))}")
print(f"address b = {hex(id(b))}")
print(f"address c = {hex(id(c))}")

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")

print("kita ubah data 0")
a[1] = "gaga"

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")






