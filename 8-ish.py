words = ("olma", "kompyuter", "kitob", "dasturlash", "python")

eng_uzun = ""

for soz in words:
    if len(soz) > len(eng_uzun):
        eng_uzun = soz

print("Eng uzun so'z:", eng_uzun)