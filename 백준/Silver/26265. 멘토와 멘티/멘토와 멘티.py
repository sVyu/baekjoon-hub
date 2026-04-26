from collections import defaultdict
import sys
input = sys.stdin.readline

mm = defaultdict(list)
for _ in range(int(input())):
    key, val = map(str, input().rstrip().split())
    mm[key].append(val)
mm = sorted(mm.items(), key=lambda x:(x[0], x[1]))
# print(mm) # type : list

for mentor, mentee in mm:
    mentee = sorted(mentee, reverse=True)
    for each_mentee in mentee:
        print(mentor, each_mentee)