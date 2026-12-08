from itertools import batched

s = "fsdfsdfs234 m:'';lK234fsdfdsqweeq"


res = list(batched(s, 5))
print(res)

l = [2] * 25
print(l)

card_number = "1234567812345678"
groups = list(batched(card_number, 4))
print(groups)
"".join(g for in groups)
res_str = " ".join(groups)