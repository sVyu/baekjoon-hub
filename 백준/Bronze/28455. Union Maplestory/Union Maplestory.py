N = int(input())
levels = [int(input()) for _ in range(N)]

def stat(level):
    val = 0
    if level >= 250: val = 5
    elif level >= 200: val = 4
    elif level >= 140: val = 3
    elif level >= 100: val = 2
    elif level >= 60: val = 1
    return val

arr = [[levels[i], stat(levels[i])] for i in range(N)]
arr = sorted(arr, key=lambda x:(-x[0]))[:42]
# print(arr)

print(sum(arr[i][0] for i in range(len(arr))), sum(arr[i][1] for i in range(len(arr))))
