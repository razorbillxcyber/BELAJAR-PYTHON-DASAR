# oprator dictionary

data_dict = {
    "nin":"ninnanan",
    "non":"nonnonno",
    "nen":"nenenann",
}

# panjang dictionary
LENDICT = len(data_dict)
print(f"panjang dictionary: {LENDICT}")

# mengecek key exist atau tidak
KEY = "nCC"
CHECKKEY = KEY in data_dict
print(f"apakah {KEY} ada di data_dict: {CHECKKEY}")

# MEngakses value (read) dengan get
print(data_dict["nin"])
print(data_dict.get("nin"))
print(data_dict.get("ncc","ncc tidak nyaho")) 

# mengupdate data
data_dict["nin"] = "nin peler"
print(data_dict)
data_dict["pon"] = "popon suka telepon"
print(data_dict)

data_dict.update({"nin":"na bobo"})
print(data_dict)

data_dict.update({"surya":"ganteng"})
print(data_dict)

# mendelet data pada dictionary
del data_dict["surya"]
print(data_dict)