def func_add(num_dict, i, p, q):
    if i not in num_dict:
        num_dict[i] = func_add(num_dict, i//p, p, q) + func_add(num_dict, i//q, p, q)

    return num_dict[i]

N, P, Q = map(int, input().split())
num_dict = dict({0: 1})

print(func_add(num_dict, N, P, Q))