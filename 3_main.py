# a = 10, a adalah variabel dengan nilai 10

# type data: Angka satuan (integer)
#koma nya (integer)
data_integer = 10000000000000000
print("data : ", data_integer)
print("-bertype : ", type(data_integer))

#type data: Angka dengan coma (float)
data_float = 1.5 
print("data : ", data_float)
print("-bertype : ", type(data_float))

#tipe data: kumpulan karakter (string)
data_string = "zeyy"
print("data : ", data_string)
print("-bertype : ", type(data_string))

#tipe data: biner true/false
data_bool = True
print("data : ", data_bool)
print("-bertype : ", type(data_bool))

#tipe data: biner true/false
data_bool = False
print("data : ", data_bool)
print("-bertype : ", type(data_bool))


##tipe data khusus

#bilanga kompleks
data_complex = complex(5,6)
print("data : ", data_complex)
print("-bertype : ", type(data_complex))

#tipe data dari bahasa C

from ctypes import c_double

data_c_double = c_double(10.5)
print("data : ", data_c_double)
print("-bertype : ", type(data_c_double))
