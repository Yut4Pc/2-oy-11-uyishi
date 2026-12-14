numbers = (14, 7, 22, 9, 31, 16, 5, 40, 11)

juft_sanoq = 0
toq_sanoq = 0
juft_yigindi = 0
toq_yigindi = 0

for son in numbers:
    if son % 2 == 0:
        juft_sanoq += 1
        juft_yigindi += son
    else:
        toq_sanoq += 1
        toq_yigindi += son

print("Juft sonlar soni:", juft_sanoq)
print("Toq sonlar soni:", toq_sanoq)
print("Juft sonlar yig'indisi:", juft_yigindi)
print("Toq sonlar yig'indisi:", toq_yigindi)