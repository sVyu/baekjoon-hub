N = int(input())
exp = list(input())
ns = [int(input()) for _ in range(N)]

stack = []
for e in exp:
    if e in "*+/-":
        n2, n1 = stack.pop(), stack.pop()
        if e == '*':    stack.append(n1*n2)
        elif e == '+':  stack.append(n1+n2)
        elif e == '/':  stack.append(n1/n2)
        else: stack.append(n1-n2)
    else:
        stack.append(ns[ord(e)-65])

# print(stack)
print('{:.2f}'.format(stack[0]))