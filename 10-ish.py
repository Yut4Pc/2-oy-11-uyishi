grades = (5, 4, 3, 5, 2, 4, 5, 3, 4, 5)

baho5 = 0
baho4 = 0
baho3 = 0
baho2 = 0
yigindi = 0

for baho in grades:
    yigindi += baho

    if baho == 5:
        baho5 += 1
    elif baho == 4:
        baho4 += 1
    elif baho == 3:
        baho3 += 1
    elif baho == 2:
        baho2 += 1

ortacha = yigindi / len(grades)

print("5 baholar:", baho5)
print("4 baholar:", baho4)
print("3 baholar:", baho3)
print("2 baholar:", baho2)
print("O'rtacha baho:", ortacha)