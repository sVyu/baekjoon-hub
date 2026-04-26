str_list = list(input())

sum = 0
for i in range(len(str_list)):
    ord_value = ord(str_list[i])

    if ord_value <= 67 : sum += 3       # ABC
    elif ord_value <= 70 : sum += 4     # DEF
    elif ord_value <= 73 : sum += 5     # GHI
    elif ord_value <= 76 : sum += 6     # JKL
    elif ord_value <= 79 : sum += 7     # MNO
    elif ord_value <= 83 : sum += 8     # PQRS
    elif ord_value <= 86 : sum += 9     # TUV
    else: sum += 10                     # WXYZ

print(sum)