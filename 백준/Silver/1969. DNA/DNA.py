import sys
input = sys.stdin.readline

n, m = map(int, input().split())
DNA_list = [list(input().rstrip()) for _ in range(n)]
new_DNA_list = ['A'] * m
min_Hamming_Distance = 0

for i in range(m):
    DNA_check_list = [0] * 26
    for j in range(n):
        # print(j, i)
        DNA_check_list[ord(DNA_list[j][i])-65] += 1
    
    max_val, max_val_idx = 0, 0
    for alphabet_idx in range(26):
        if max_val < DNA_check_list[alphabet_idx]:
            max_val = DNA_check_list[alphabet_idx]
            max_val_idx = alphabet_idx
    
    new_DNA_list[i] = chr(max_val_idx + 65)
    min_Hamming_Distance += sum(DNA_check_list) - DNA_check_list[max_val_idx]

print(*new_DNA_list, sep='')
print(min_Hamming_Distance)