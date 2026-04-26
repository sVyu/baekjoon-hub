list_a = [input() for _ in range(3)]

if list_a[1] == '+':
    print(int(list_a[0])+int(list_a[2]))
elif list_a[1] == '*':
    print(int(list_a[0])*int(list_a[2]))
else:
    print("not supported operator")