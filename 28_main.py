# ---LIST---

# Kumpulan data numbers
data_angka = [1,2,3]
print(data_angka)

# kumpulan data string
data_string = {"zeyy","tobi","robi"}
print(data_string)

# kumpulan data boolean
data_boolean = [True, False, True, True]
print(data_boolean)

# kumpulan campuran
data_campuran = [1,"kopi",2,"bala-bsla"]
print(data_campuran)

## cara alternatif membuat list
data_range = range(0,10,2)
print(data_range)
data_list = list(data_range)
print(data_list)

# membuat list dengan for loop, list comprehension
list_pake_for = [i**3 for i in range(1,10)]
print(list_pake_for)

# membuat list pakai for pakai if
list_pake_for_if = [i for i in range(0,10) if i != 5]
print(list_pake_for_if)

list_pake_for_if = [i for i in range(0,10) if i%2 == 0]
print(list_pake_for_if)

list_pake_for_if = [i**2 for i in range(0,10) if i%2 !=0]
print(list_pake_for_if)
