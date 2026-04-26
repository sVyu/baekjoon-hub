num = int(input())
num_5kg = 0
backup_num = num

for i in range(num//5, -1, -1):
    num_5kg = i
    num = backup_num - num_5kg * 5
    if(num % 3 == 0):
        print(num_5kg + (num//3))
        quit()
    else: continue

print(-1)