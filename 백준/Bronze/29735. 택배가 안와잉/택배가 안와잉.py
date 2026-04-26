s, e = map(str, input().split())
N, T = map(int, input().split())

sh, sm = map(int, s.split(':'))
eh, em = map(int, e.split(':'))
# print(ss, se)

s_time = sh*60+sm
e_time = eh*60+em
# print(s_time, e_time)
gap = e_time - s_time

cnt_per_day = (gap-1) // T
# tot_day = (N+1)//cnt_per_day
tot_day = N//cnt_per_day
s_time += ((N+1)-tot_day*cnt_per_day)*T

print(tot_day)
print(f'{str(s_time//60).zfill(2)}:{str(s_time%60).zfill(2)}')