R, C = map(int, input().split())

board = [input() for _ in range(R)]
words = []
for x in range(R):
    ss = board[x].split('#')
    [words.append(s) for s in ss if len(s) >= 2]

for y in range(C):
    ss = ''.join([board[x][y] for x in range(R)]).split('#')
    [words.append(s) for s in ss if len(s) >= 2]

print(sorted(words)[0])