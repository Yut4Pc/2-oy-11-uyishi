numbers = ()

for i in range(6):
    son = int(input("Son kiriting: "))
    numbers += (son,)

yigindi = 0

for son in numbers:
    if son % 2 == 0:
        yigindi += son

print("Juft sonlar yig'indisi:", yigindi)