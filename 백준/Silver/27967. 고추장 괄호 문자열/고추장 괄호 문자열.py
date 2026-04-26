N = int(input()) 
S = list(input())
# print(S)

# left_bracket, right_bracket
G, lb, rb = 0, 0, 0
for s in S:
    if s == '(':
        lb += 1
    elif s == ')':
        rb += 1
    else: #'G'
        G += 1
# print(G, lb, rb)

# a-b = -gap, a+b = G
gab = -(lb-rb)
need_lb = (G+gab)//2
for s in S:
    if s == 'G':
        if need_lb > 0:
            print('(', end='')
            need_lb -= 1
        else:
            print(')', end='')
    else:
        print(s, end='')