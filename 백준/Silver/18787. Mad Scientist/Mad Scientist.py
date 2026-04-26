num = int(input())
string_A = list(input())
string_B = list(input())

flipinator_3000_on = False
count = 0
for i in range(num):
    if(string_A[i] != string_B[i]):
        # if(~flipinator_3000_on): # 이건 numpy 식
        if(not flipinator_3000_on):
            flipinator_3000_on = True
            count += 1
        else: continue
    else:
        flipinator_3000_on = False
        continue
    # print(i, flipinator_3000_on, count)

print(count)