N = int(input())
print("int a;")
print("int *ptr = &a;")
for i in range(2, N+1):
    print('int {0}ptr{1} = &ptr{2};'.format("*"*i, i, (i-1 if i >= 3 else "")))