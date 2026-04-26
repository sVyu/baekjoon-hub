def solve():
    n = int(input())
    
    ans, min_area = [], int(1e7)
    for a in range(1, n+1):
        if n % a == 0:
            b_times_c = n//a
            for b in range(1, b_times_c+1):
                if b_times_c % b == 0:
                    c = b_times_c // b
                    # print(a, b, c)

                    if min_area > 2*(a*b + b*c + c*a) :
                        min_area = 2*(a*b + b*c + c*a)
                        ans = [a, b, c]

    print(*ans)

solve()