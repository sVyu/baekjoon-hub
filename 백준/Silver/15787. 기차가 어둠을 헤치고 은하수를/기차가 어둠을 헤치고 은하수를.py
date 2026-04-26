import sys
input = sys.stdin.readline

N, M = map(int, input().split())
trains = [0] * (N+1)
cut = (1 << 20)-1

for _ in range(M):
    cmd = list(map(int, input().split()))
    if cmd[0] == 1:
        i, x = cmd[1:]
        trains[i] |= 1 << (x-1)
    elif cmd[0] == 2:
        i, x = cmd[1:]
        trains[i] &= ~(1 << (x-1))
    elif cmd[0] == 3:
        i = cmd[1]
        trains[i] *= 2
        trains[i] &= cut
    else:
        i = cmd[1]
        trains[i] //= 2

train_set = set()
for t in trains[1:]:
    if t not in train_set:
        train_set.add(t)

print(len(train_set))