M, N = map(int, input().split())
ns = [[i, '_'] for i in range(M, N+1)]

n_dict = dict({
    0 : 'zero',
    1 : 'one',
    2 : 'two',
    3 : 'three',
    4 : 'four',
    5 : 'five',
    6 : 'six',
    7 : 'seven',
    8 : 'eight',
    9 : 'nine',
})
# print(n_dict)

def w(n):
    a = []
    while n > 0:
        a.append(n_dict[n%10])
        n //= 10
    return ' '.join(a[::-1])

for i in range(N-M+1):
    ns[i][1] = w(ns[i][0])

ns.sort(key=lambda x:(x[1]))
# print(ns)

for i in range(N-M+1):
    print(ns[i][0], end=' ')
    if i % 10 == 9:
        print()