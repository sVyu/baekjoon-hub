import sys
from queue import Queue
input = sys.stdin.readline

# 입력 데이터로 for 문, 중요도 높은 문서를 확인하기 위해 sorted list 추가
case_num = int(input())
for i in range(case_num):
    n, m = map(int, input().split())
    test_case = list(map(int, input().split()))
    test_case_sorted= sorted(test_case.copy())
    # print(test_case_sorted)

    # test_case 값에 index를 추가로 포함하는 리스트를 que에 put()
    que = Queue()
    count = 0
    for j in range(n):
        que.put([test_case[j], j])
    # print(que.queue)

    # que가 비어있지 않는 한 get()을 반복하면서 확인
    while que.qsize():
        get_value = que.get()
        # print(get_value)
        # 우선도가 가장 높은 수일 경우, sorted[-1] pop(), count 증가
        if(get_value[0] == test_case_sorted[-1]):
            test_case_sorted.pop()
            count += 1
            # 원하는 index의 값까지 get()에 성공했을 경우 count 출력하고 종료
            if(get_value[1] == m):
                print(count)
                break
        # 우선도가 떨어지는 수일 경우, 다시 que에 추가
        else: que.put(get_value)