words = ("kitob", "maktab", "dasturlash", "kompyuter")
unlilar = []

for soz in words:
    for harf in soz:
        if harf in "aeiou":
            unlilar.append(harf)

print(unlilar)