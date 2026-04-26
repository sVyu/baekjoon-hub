N = int(input())
A, PA, B, PB = map(int, input().split())

switch = False
if A / PA < B / PB:
    switch = True
    A, PA, B, PB = B, PB, A, PA

quo1 = N//PA
total_power = A * quo1
rest_money = N - (quo1 * PA)

quo2 = rest_money // PB
total_power += B * quo2
rest_money -= (quo2 * PB)

max_power = total_power
max_A, max_B = quo1, quo2
# print("[1]", max_power, quo1, quo2)

while rest_money > 0:
    # 1개 빼고
    if quo1 > 0:
        quo1 -= 1
    else:
        break

    total_power -= A
    rest_money += PA

    if rest_money >= PB:
        tmp_quo = rest_money // PB
        quo2 += tmp_quo
        total_power += B * tmp_quo
        rest_money -= tmp_quo * PB

        if max_power < total_power:
            max_power = total_power
            max_A, max_B = quo1, quo2

if not switch: print(max_A, max_B)
else: print(max_B, max_A)