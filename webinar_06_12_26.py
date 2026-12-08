#           0.   1.   2.
letters = ["d", "o", "g"]
res_str = "" # empty string
print(len(res_str))

for let in letters:
    # res_str = res_str + let
    res_str += let

print(res_str)
res_str = "".join(letters)
print(res_str)
#_____________________________________________

words = ["My", "name", "is", "Alexey"]
res_str = ""
for word in words:
    res_str += word + " "

print(res_str)

res_str = " ".join(words)
print(res_str)
#______________________________________________

names = ["Hanna", "Alex", "John", "Jessy"]
res_str = ", ".join(names)
print(res_str)
#______________________________________________

fruits = ["kiwi", "apple", "grape"]
res_str = "\n".join(fruits)
print(res_str)
#______________________________________________

numbers = (1, 2, 3)
# 1-2-3
res_str = "-".join(str(n) for n in numbers)
print(res_str)