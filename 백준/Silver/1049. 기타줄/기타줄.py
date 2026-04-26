n, m = map(int, input().split())
string_list = [list(map(int, input().split())) for _ in range(m)]
# print(string_list)

min_string6, min_string1 = string_list[0][0], string_list[0][1]

for i in range(len(string_list)):
    if(string_list[i][0] < min_string6):
        min_string6 = string_list[i][0]
    if(string_list[i][1] < min_string1):
        min_string1 = string_list[i][1]
# print(min_string6, min_string1)

if(min_string6 < (min_string1 * 6)):
    if(min_string6 < min_string1 * (n%6)):
        print(min_string6 * ((n//6)+1))
    else: print(min_string6 * (n//6) + min_string1 * (n%6))
else:
    print(min_string1 * n)