from queue import Queue

n, k = map(int, input().split())
que = Queue()
count = 0

# 1부터 n까지 queue에 put()
for i in range(1, n+1):
    que.put(i)
# print(que.queue)

# 요세푸스 순열 list 생성
Josephus_permutation_list = []
while que.qsize():
    count += 1
    get_value = que.get()
    if(count % k) == 0:
        # print(get_value)
        Josephus_permutation_list.append(get_value)
    else: que.put(get_value)

# 출력
print("<", end= '')
for i in range(n-1):
    print("{0}, ".format(Josephus_permutation_list[i]), end= '')
print(Josephus_permutation_list[-1], end='')
print(">", end= '')