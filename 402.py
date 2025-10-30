a = input("Введіть рядок: ")
freq = {}
for ch in a:
    if ch.isalpha():
        ch = ch.upper()
        freq[ch] = freq.get(ch, 0) + 1
max_count = max(freq.values())
most_common = sorted([ch for ch, count in freq.items() if count == max_count])
print(f"Найпоширеніша літера: {''.join(most_common)}")
print(f"Скільки разів зустрічається: {max_count}")