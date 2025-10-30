a = int(input("Введіть рядок з нулів і одиниць: "))
max_0 = 0
cur_0 = 0
for ch in str(a):
    if ch == '0':
        cur_0 += 1
        if cur_0 > max_0:
            max_0 = cur_0
    else:
        cur_0 = 0
print("Найдовша послідовність нулів:", max_0)