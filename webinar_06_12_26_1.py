from timeit import timeit

words = ["hello"] * 1000000
print(len(words)) # 1000000

def plus_equals():
    res = ""
    for word in words:
        res += word
    return

def join_concat():
    return "".join(words)

time = (
    timeit(plus_equals, number=10))
print("+= :", time)

time = (
    timeit(join_concat, number=10))
print("join :", time)