#oprasi logika dan boolean

# NOT, OR, AND, XOR

# NOT
print('=====NOT=====')
a = False
c = not a
print('data boolean =',a)
print('-------------NOT')
print('data c =',c)

# OR
print('=====NOT=====')
a = False
b = False
c = a or b
print(a,'or',b,'=',c)
a = False
b = True
c = a or b
print(a,'or',b,' =',c)
a = True
b = False
c = a or b
print(a ,' or',b,'=',c)
a = True
b = True
c = a or b
print(a,' or',b,' =',c)

# AND
print('=====AND=====')
a = False
b = False
c = a and b
print(a,'AND',b,'=',c)
a = False
b = True
c = a and b
print(a,'AND',b,' =',c)
a = True
b = False
c = a and b
print(a ,' AND',b,'=',c)
a = True
b = True
c = a and b
print(a,' AND',b,' =',c)

# XOR
print('=====XOR=====')
a = False
b = False
c = a ^ b
print(a,'XOR',b,'=',c)
a = False
b = True
c = a ^ b
print(a,'XOR',b,' =',c)
a = True
b = False
c = a ^ b
print(a ,' XOR',b,'=',c)
a = True
b = True
c = a ^ b
print(a,' XOR',b,' =',c)

