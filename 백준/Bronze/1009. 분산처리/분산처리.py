nums = dict()
nums[0] = [10]
nums[1] = [1]
nums[2] = [2, 4, 8, 6]
nums[3] = [3, 9, 7, 1]
nums[4] = [4, 6]
nums[5] = [5]
nums[6] = [6]
nums[7] = [7, 9, 3, 1]
nums[8] = [8, 4, 2, 6]
nums[9] = [9, 1]

for _ in range(int(input())):
    ans = 1
    a, b = map(int, input().split())
    a %= 10
    print(nums[a][(b-1)%len(nums[a])])