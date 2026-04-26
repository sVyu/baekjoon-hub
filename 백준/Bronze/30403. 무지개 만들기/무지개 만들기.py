N = int(input())
ss = input()

small_pos, big_pos = True, True
for s in 'roygbiv':
    if s not in ss:
        small_pos = False
        break

for s in 'ROYGBIV':
    if s not in ss:
        big_pos = False
        break

if small_pos and big_pos:
    print('YeS')
elif small_pos:
    print('yes')
elif big_pos:
    print("YES")
else:
    print('NO!')