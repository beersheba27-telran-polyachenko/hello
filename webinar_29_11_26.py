# dictionary
#           key  value
# dict -> {"Ford": 5, "Mazda": 7, "Kia": 4, "Volvo": 2}

cars: dict[str, int] = {"Ford": 5, 
                        "Mazda": 7, 
                        "Kia": 5, 
                        "Volvo": 2}
print(cars)
cars["Isuzu"] = 3
print(cars)
value = cars.get("Mazda")
print(value)
cars["Mazda"] += 5 
print(cars)
value = cars.get("Ford")
print(value)

for key in cars:
    print(key, end=" -> ")
    print(cars.get(key))

"""
    Ford -> 5
    Mazda -> 12
    Kia -> 5
    Volvo -> 2
    Isuzu -> 3
"""
items = cars.items()
print(items)
items_list = list(items)
print(items_list)
#[('Ford', 5), ('Mazda', 12), ('Kia', 5), 
# ('Volvo', 2), ('Isuzu', 3)]
keys = cars.keys()
print(keys)
value = cars.values()
print(value)

s = "bbacbaaccc" 
#
# {"b": 3, "a": 3, "c": 4}
symbols = {}
for sym in s:
    if sym not in symbols:
        symbols[sym] = 0
    symbols[sym] += 1

print(symbols)

# homework
s = "hello money happy hello hello happy"
# res = s.count(" ")

words = s.split(" ")
dict_words = {}
for word in words:
    if word not in dict_words:
        dict_words[word] = 0
    dict_words[word] += 1
print(dict_words)