import sys
input = sys.stdin.readline

for _ in range(int(input())):
    standard_list, target_list = map(list, input().split())
    # print(standard_list, target_list)

    print("Distances:", end=' ')
    for i in range(len(standard_list)):
        ans = ord(target_list[i]) - ord(standard_list[i])
        if ans < 0 : ans += 26
        print(ans, end=' ')
    print()