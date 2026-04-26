import sys
input = sys.stdin.readline

N = int(input())
# polices, target
pxys = [list(map(int, input().split())) for _ in range(N)]
tx, ty = map(int, input().split())

# → ← ↑ ↓
pos = [1]*4

for px, py in pxys:
    if not sum(pos):
        break

    # 도둑 기준으로 유리한 좌표 이동 수 계산
    gap_x = abs(tx-px)
    gap_y = abs(ty-py)
    sign_x = 1 if (tx-px) > 0 else -1
    sign_y = 1 if (ty-py) > 0 else -1

    # →
    sub_x = sign_x*gap_x
    if (sub_x + gap_y) <= 0:
        pos[0] = 0

    # ←
    sub_x = -sign_x*gap_x
    if (sub_x + gap_y) <= 0:
        pos[1] = 0

    # ↑
    sub_y = sign_y*gap_y
    if (gap_x + sub_y) <= 0:
        pos[2] = 0

    # ↓
    sub_y = -sign_y*gap_y
    if (gap_x + sub_y) <= 0:
        pos[3] = 0

print("YES" if sum(pos) else "NO")