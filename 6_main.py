# oprasi aritmatika

a = 10
b = 3

# oprasi tambah +
hasil = a + b
print(a,'+',b,'=', hasil)

# oprasi pengurangan -
hasil = a - b
print(a,'-',b,'=', hasil)

# oprasi perkalian
hasil = a * b
print(a,'*',b,'=', hasil)

# oprasi pembagian /
hasil = a / b
print(a,'/',b,'=', hasil)

# oprasi eksponen (pangkat) **
hasil = a ** b
print(a,'**',b,'=', hasil)

# oprasi modulus %
hasil = a % b
print(a,'%',b,'=', hasil)

# oprasi floor division //
hasil = a // b
print(a,'//',b,'=', hasil)

# prioritas oprasi, operational precedence

'''
    1.()
    2. eksponen
    3. perkalian dan teman-teman * / ** % //
    4, pertambahan dan pengurangan + -
'''

x = 3
y = 2
z = 4

hasil = x ** y * z + x / y - y % z // x
print(x,'**',y,'*',z,'+',x,'/',y,'-',y,'%',z,'//',x,'=', hasil) 

hasil = x + y * z
print(x,'+',y,'*',z,'=', hasil)

hasil = (x + y) * z
print('(',x,'+',y,') *',z,'=', hasil)
