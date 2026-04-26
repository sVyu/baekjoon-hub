import sys
input = sys.stdin.readline

hh_1, mm_1, ss_1 = map(int, input().split(":"))
hh_2, mm_2, ss_2 = map(int, input().split(":"))

time_1 = hh_1 * 3600 + mm_1 * 60 + ss_1
time_2 = hh_2 * 3600 + mm_2 * 60 + ss_2

gab = time_2 - time_1
if gab < 0: gab += 86400

print("{0:02d}:{1:02d}:{2:02d}".format(gab//3600, (gab%3600)//60, gab%60, sep=':'))