# Looping dictionary

teman_teman = {
    "kik":"kiki kuku",
    "kak":"kaka keke",
    "kuk":"kuku kaka",
    "kek":"keke koko",
    "kok":"koko keke"
}

# looping first try (yang keluar adalah key)

for teman in teman_teman:
    print(teman)

# oprator untuk mengambil item / iterable
keys = teman_teman.keys()
print(keys)

for key in teman_teman.keys():
    print(teman_teman.get(key))

values = teman_teman.values()
print(values)

for value in teman_teman.values():
    print(value)

items = teman_teman.items()
print(items)

for item in teman_teman.items():
    print(item)

for key,value in teman_teman.items():
    print(f"key = {key}, value = { value}")
    