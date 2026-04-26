s = input()
check = input()
step = 0
count = 0

for i in range(len(s)):
    # if((step+1 > len(s)) or (step+len(check)+1 > len(s))):
    if(i + len(check) > len(s)):
        break

    else:
        if(s[step+i:step+len(check)+i] == check[0:]):
            step += len(check)-1   # i가 증가해서 -1
            count += 1

print(count)