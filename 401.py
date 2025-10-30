a = input("Введіть вираз (наприклад, 12-5+3): ")
total = 0
current = ""
sign = 1
for ch in a:
    if ch.isdigit():
        current += ch
    else:
        total += sign * int(current)
        current = ""
        if ch == '+':
            sign = 1
        elif ch == '-':
            sign = -1
if current != "":
    total += sign * int(current)
print(f"Результат {a} = {total}")