a = input("Введіть рядок: ")
l = 0
d = 0
for ch in a:
    if ch.isalpha():
        l += 1
    elif ch.isdigit():
        d += 1
print("Кількість літер:", l)
print("Кількість цифр:", d)