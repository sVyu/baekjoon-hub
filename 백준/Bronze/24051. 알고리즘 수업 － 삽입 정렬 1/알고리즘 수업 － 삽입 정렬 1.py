import sys
input = sys.stdin.readline

def insertion_sort(numbers, val):
    n = len(numbers)
    cnt = 0
    num = 0

    if(val > (n*(n-1))//2):
        return
    
    for i in range(1, n):
        now = numbers[i]
        j = i - 1
        # 0부터 i-1까지는 정렬 되어있는 상태
        while j >= 0 and numbers[j] > now:
            numbers[j + 1] = numbers[j]
            cnt += 1
            j -= 1

            # num = numbers[j + 1]
            if cnt == val:
                num = numbers[j + 1]
                return num

        # 기존 (오름차순) 정렬에 1번이라도 변화가 있었다면, now가 들어갈 자리에 저장
        if((j+1) != i):
            numbers[j + 1] = now
            cnt += 1

        if (cnt == val):
            num = numbers[j + 1]
            return num

A, B = map(int, input().split())
numbers = list(map(int, input().split()))

result_value = insertion_sort(numbers, B)
if(result_value is None): print(-1)
else: print(result_value)