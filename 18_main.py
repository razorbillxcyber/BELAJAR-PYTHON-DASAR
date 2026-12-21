# Width and multiline

# Data

data_nama = "Robi sobari"
data_umur = 16
data_tinggi = 160.1
data_nomor_sepatu = 43

#  string standar 
data_string = f"nama = {data_nama}, umur = {data_umur}, tinggi = {data_tinggi}, sepatu = {data_nomor_sepatu}"
print(data_string)

# String multiline (dengan mengunakan enter dan newline \n)
data_string = f"nama = {data_nama}, \numur = {data_umur}, \ntinggi = {data_tinggi}, \nsepatu = {data_nomor_sepatu}"
print(data_string)

# String multiline (kutip triplets)
data_string = f"""nama = {data_nama}, \numur = {data_umur}, \ntinggi = {data_tinggi}, \nsepatu = {data_nomor_sepatu}"""
print(data_string)

print("\n"+5*"="+"Data string"+5*"=")

# Menagtur Lebar
data_nama = "Robi Sobari"
data_tinggi = 168.9
data_string = f"""nama = {data_nama}, \numur = {data_umur}, \ntinggi = {data_tinggi}, \nsepatu = {data_nomor_sepatu}"""
print(data_string)
print("\n"+5*"="+"Data string"+5*"=")
