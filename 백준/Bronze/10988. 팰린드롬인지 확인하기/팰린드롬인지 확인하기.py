word_list = list(input())

check = 1
for i in range(int(len(word_list)/2)):
    if(word_list[i] != word_list[-(i+1)]):
        check = 0
        break
    else:
        continue

print(check)