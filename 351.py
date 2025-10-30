a = input("Введіть вираз (наприклад 2*3*4*5): ")
p = a.split("*")
n = [int(p) for p in p]
r = 1
for n in n:
    r *= n
print(f"Результат {a} = {r}")