ls = list(range(1,74))
ls3 = []
gap = []
extraelem = len(ls)%3
for i in ls:
    gap.append(i)
    if i % 3 == 0:
        print(f"{i} and ls is {gap}")
        newls = list(gap)
        ls3.append(newls)
        gap.clear()
if extraelem > 0:
    newls = list(ls[len(ls)-1:])
    ls3.append(newls)
print(ls3)
