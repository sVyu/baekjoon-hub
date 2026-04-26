ss = list(input())
len_ss = len(ss)
ans = []
token = ''

def four_digits(t):
    while len(t) < 4:
        t = '0' + t
    return t

i = 0
while i < len(ss):
    s = ss[i]
    if s != ':':
        token += s
    else:
        ans.append(four_digits(token))
        token = ''

        if i < (len_ss-1) and ss[i+1] == ':':
            ans.append('_')
            i += 2
            continue
    i += 1

if token != '':
    ans.append(four_digits(token))
# print(ans)

new_ans = []
for a in ans:
    if a != '_':
        new_ans.append(a)
    else:
        for _ in range(8-len(ans)+1):
            new_ans.append('0000')
# print(new_ans)

print(':'.join(new_ans))