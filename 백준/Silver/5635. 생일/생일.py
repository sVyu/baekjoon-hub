import sys
input = sys.stdin.readline

earlist_birth_name, latest_birth_name= '', ''
earlist_birth, latest_birth = [31, 12, 2010], [1, 1, 1990]
for _ in range(int(input())):
    name, dd, mm, yy = map(str, input().split())
    dd, mm, yy = map(int, [dd, mm, yy])
    
    if earlist_birth[2] > yy or\
        (earlist_birth[2] == yy and earlist_birth[1] > mm) or\
        (earlist_birth[2] == yy and earlist_birth[1] == mm and earlist_birth[0] > dd) :
        earlist_birth = [dd, mm, yy]
        earlist_birth_name = name

    if latest_birth[2] < yy or\
        (latest_birth[2] == yy and latest_birth[1] < mm) or\
        (latest_birth[2] == yy and latest_birth[1] == mm and latest_birth[0] < dd) :
        latest_birth = [dd, mm, yy]
        latest_birth_name = name

print(latest_birth_name, earlist_birth_name, sep='\n')