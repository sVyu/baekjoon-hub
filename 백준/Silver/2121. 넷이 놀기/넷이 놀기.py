N = int(input())
A, B = map(int, input().split())
pts = [list(map(int, input().split())) for _ in range(N)]
# print(pts)

pt_dict = dict()
for x, y in pts:
    if x not in pt_dict:
        pt_dict[x] = set({y})
    else:
        pt_dict[x].add(y)
# print(pt_dict)

dists = [[A, B], [B, A]]
ans = 0

for pt in pts:
    pos = True
    for px, py in [[x, y] for x in [0, A] for y in [0, B]]:
        # print("px, py", px, py)
        nx, ny = pt[0]+px, pt[1]+py
        if (nx not in pt_dict) or (ny not in pt_dict[nx]):
            pos = False
            break

    if pos:
        ans += 1

print(ans)