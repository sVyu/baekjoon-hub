def palindrome_check(num):
    num_list = list(map(int, str(num)))
    idx_left, idx_right = 0, len(num_list)-1

    while idx_left <= idx_right:
        if num_list[idx_left] != num_list[idx_right]:
            return False
        idx_left += 1
        idx_right -= 1
    return True

def prime_check(num):
    if num == 1: return False
    elif num == 2: return True
    elif num % 2 == 0: return False
    else:
        for div in range(3, (num//3)+1, 2):
            if num % div == 0:
                return False
        return True

def solve():
    num = int(input())
    while True:
        if palindrome_check(num):
            if prime_check(num):
                print(num)
                return
        num += 1

solve()