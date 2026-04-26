for _ in range(int(input())):
    n_list, n = [], int(input())
    while n > 0:
        n_list.append(n%2)
        n //= 2
    
    for i in range(len(n_list)):
        if n_list[i] == 1: print(i, end=' ')