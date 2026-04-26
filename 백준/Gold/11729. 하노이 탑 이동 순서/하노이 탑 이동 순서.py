N = int(input())

def hanoi(n, start, tmp, end):
    if n <= 1:
        print(start, end)
        return
    
    hanoi(n-1, start, end, tmp)
    print(start, end)
    hanoi(n-1, tmp, start, end)

print(2**N-1)
hanoi(N, 1, 2, 3)