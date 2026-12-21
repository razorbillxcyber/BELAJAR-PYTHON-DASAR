# copy dictionary

teman_teman = {
    "kik":"kiki kuku",
    "kak":"kaka kiki",
    "kuk":"kuku kaka",
    "kek":"keke koko",
    "kok":"koko keke"
}

friends = teman_teman.copy()

print(f"teman-teman: {teman_teman}\n")
print(f"friends: {friends}\n")

teman_teman["kak"] = "kaka si plerrr"
print(f"teman-teman: {teman_teman}\n")
print(f"friends: {friends}\n")

# pop dictionary (berdasarkan key)
dataKuku = friends.pop("kuk")
print(f"teman-teman: {teman_teman}\n")
print(f"friends: {friends}\n")

# popitem dictionary (yang terakhir ajah)
dataTerakhir = friends.popitem()
print(f"data terakhir: {dataTerakhir}\n")
print(f"friends: {friends}\n")


