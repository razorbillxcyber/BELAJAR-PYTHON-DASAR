import datetime

mahasiswa1 = {
    'nama':'rusdi barber',
    'nim':'1232490',
    'sks_lulus':'210',
    'beasiswa':False,
    'lahir':datetime.datetime(2002,2,20)
}

mahasiswa2 = {
    'nama':'amba tukam',
    'nim':'1239790',
    'sks_lulus':'180',
    'beasiswa':True,
    'lahir':datetime.datetime(2001,1,10)
}

mahasiswa3 = {
    'nama':'imut ngemut',
    'nim':'1267490',
    'sks_lulus':'250',
    'beasiswa':False,
    'lahir':datetime.datetime(2003,3,30)
}

data_mahasiswa = {
    'MAH001':mahasiswa1,
    'MAH002':mahasiswa2,
    'MAH003':mahasiswa3
}

print(f"{'KEY':<6} {'Nama':<17} {'SKS':<3} {'Beasiswa':<9} {'Lahir':<10}")
print("-"*50)

for mahasiswa in data_mahasiswa:
    KEY = mahasiswa

    NAMA = data_mahasiswa[KEY]['nama']
    NIM = data_mahasiswa[KEY]['nim']
    SKS = data_mahasiswa[KEY]['sks_lulus']
    BEASISWA = data_mahasiswa[KEY]['beasiswa']
    LAHIR = data_mahasiswa[KEY]['lahir'].strftime("%x")
    
    print(f"{KEY:<6} {NAMA:<17} {SKS:<3} {BEASISWA:^9} {LAHIR:<10}")
