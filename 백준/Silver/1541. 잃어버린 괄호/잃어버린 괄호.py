def sum_list(now_str):
    num_list = list(map(int, now_str.split('+')))
    # print(num_list)
    return sum(num_list)

def solve():
    str_input = input().split('-')
    # print(str_input)

    # 마이너스 나오기 전 값들은 다 더할 수 밖에 없음
    total_sum = sum_list(str_input[0])

    # 첫 번째 마이너스 이후의 값들은 모두 마이너스 처리
    for i in range(1, len(str_input)):
        total_sum -= sum_list(str_input[i])

    return total_sum

print(solve())