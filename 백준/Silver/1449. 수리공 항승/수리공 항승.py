hole_num, tape_length = map(int, input().split())
hole_list = list(map(int, input().split()))
hole_list.sort()

cnt_tape = 1
rest_tape_length = tape_length - 1


for i in range(1, len(hole_list)):

    # 현재 테이프로 커버가 되는 경우
    if(hole_list[i] - hole_list[i-1]) <= rest_tape_length:
        rest_tape_length -= (hole_list[i] - hole_list[i-1])

    # 안 되는 경우
    else:
        # print(rest_tape_length)
        rest_tape_length = tape_length -1
        cnt_tape += 1

print(cnt_tape)