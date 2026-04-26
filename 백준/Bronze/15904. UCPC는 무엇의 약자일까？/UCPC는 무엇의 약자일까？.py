string_list = list(str(input()))
# print(string_list)

check = 0
for i in string_list:
    if(i == 'U') & (check == 0):
        check += 1
    elif(i == 'C') & (check == 1):
        check += 1
    elif(i == 'P') & (check == 2):
        check += 1
    elif(i == 'C') & (check == 3):
        check += 1
        break
    
if(check == 4): print("I love UCPC")
else: print("I hate UCPC")