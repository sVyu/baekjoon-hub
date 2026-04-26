# dec to oct
def d_to_o(n):
    n = int(n)
    sign = 1 if n > 0 else -1
    n = abs(n)
    s = ''
    while n > 0:
        s += str(n % 8)
        n //= 8
    return sign*int(''.join(s[::-1]) if s else 0)

# oct to dec
def o_to_d(n):
    n = int(n)
    sign = 1 if n > 0 else -1
    n = abs(n)
    k, m = 0, 1
    while n > 0:
        k += (n % 10)*m
        n //= 10
        m *= 8
    return sign*int(k)

def solve():
    exp = input()
    ans = -1

    if '*' in exp:
        a, b = map(o_to_d, exp.split('*'))
        ans = d_to_o(a*b)
    elif '/' in exp:
        a, b = map(o_to_d, exp.split('/'))
        if b == 0:  ans = 'invalid'
        else:       ans = d_to_o(a//b)
    elif '+' in exp[1:]:
        a, b = map(o_to_d, exp.split('+')[-2:])
        ans = d_to_o(a+b)
    else:
        new_ab = [-1, -1]
        for i in range(len(exp)-1, -1, -1):
            if exp[i] == '-':
                new_ab = [exp[:i], exp[i+1:]]
                # print(new_ab)
                break
        a, b = map(o_to_d, new_ab)
        ans = d_to_o(a-b)

    print(ans)

solve()