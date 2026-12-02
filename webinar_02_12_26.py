# ASCII   A - 65    a - 97
# 0 - 127 range(0, 128)
def code_symbol():
    for sym in range(32, 127):
        print(sym,"->", chr(sym))

code_symbol()

print(chr(66)) # B
print(ord("B")) # 66

# Unicode
print(ord("Й"), "->", "Й")
print(ord("א"), "->", "א")
print(chr(1488 + 21))
print(chr(8364), "->", "8364")

sym = chr(45)
print(sym)
sym = chr(121)
print(sym)
sym = chr(1089)
print(sym)
sym = chr(11191)
print(sym)

# UTF - 8 [0][1][1][0][1][0][1][0]
# ASCII -> 1 byte
# Russian, Herbrew - > 2 byte
# Chinese -> 3 byte
# emojie -> 4 byte


b = "A".encode("utf-8")
print(b)
b = "Й".encode("utf-8")
print(b)
b = "🚀".encode("utf-8")
print(b)
b = "福".encode("utf-8")
print(b)

b = b'\xe7\xa6\x8f'
print(b.decode("utf-8"))
b = b'\xf0\x9f\x9a\x80'
print(b.decode("utf-8"))