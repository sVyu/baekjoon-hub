import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
s = list(input().rstrip())

rs, bs = [], []
for i in range(N):
    if s[i] == 'R':
        rs.append(i)
    elif s[i] == 'B':
        bs.append(i)
# print(rs)
# print(bs)
rlen = len(rs)
blen = len(bs)

for _ in range(Q):
    l, r = map(int, input().split())
    # print(l, r)

    ri, rl, rr = -1, 0, rlen-1
    while rl <= rr:
        rmid = (rl+rr)//2
        # print(rl, rr, rmid, ri)

        if l <= rs[rmid] <= r:
            ri = rmid
            rr = rmid-1
        elif rs[rmid] < l:
            rl = rmid+1
        elif rs[rmid] > r:
            rr = rmid-1
    # print(ri)

    bi, bl, br = -1, 0, blen-1
    while bl <= br:
        bmid = (bl+br)//2
        # print(bl, br, bmid, bi)

        if l <= bs[bmid] <= r:
            bi = bmid
            bl = bmid+1
        elif bs[bmid] < l:
            bl = bmid+1
        elif bs[bmid] > r:
            br = bmid-1
    # print(bi)

    # print("ri, bi", ri, bi)
    if (ri != -1) and (bi != -1) and (ri < (rlen-1)) and (bi > 0) and (rs[ri+1] < bs[bi-1]):
        print(rs[ri], rs[ri+1], bs[bi-1], bs[bi])
    else:
        print(-1)