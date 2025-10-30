a = input("Введіть перший рядок: ")
b = input("Введіть другий рядок: ")
if len(a) > len(b):
    print("Довший рядок:", a)
elif len(b) > len(a):
    print("Довший рядок:", b)
else:
    print("Довжина рядків однакова, equally")