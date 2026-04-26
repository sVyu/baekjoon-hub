N = int(input())
words = [list(input().split()) for _ in range(N)]
wds = [['_'] for _ in range(5*N)]

for x in range(N):
    for y in range(5):
        a, n = words[x][y].split('-')
        wds[5*x+y] = [words[x][y], ord(a)*1000+int(n), 0]

wds.sort(key=lambda x:(x[1]))
for k in range(5*N):
    wds[k][2] = k+1
# print(wds)

wd_dict = dict({})
for w in wds:
    wd_dict[w[0]] = w[2]
# print(wd_dict)

words = [[wd_dict[words[x][y]] for y in range(5)] for x in range(N)]
# print(words)

target = 1
stack = []
pos = True

for x in range(N):
    for y in range(5):
        while stack and stack[-1] == target:
            target = stack.pop()+1
        stack.append(words[x][y])

while stack and stack[-1] == target:
    target = stack.pop()+1

print('GOOD' if target > 5*N else 'BAD')