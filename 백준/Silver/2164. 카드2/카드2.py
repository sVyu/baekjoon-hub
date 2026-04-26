from collections import deque

num = int(input())
que = deque()

for i in range(1, num+1):
    que.append(i)
# print(que)

throw_away_check = True
while len(que) > 1:
    if(throw_away_check == True):
        # print("버리기 : ", que.popleft())
        que.popleft()
        throw_away_check = False
    else: # False
        value = que.popleft()
        # print("아래로 옮기기", value)
        que.append(value)
        throw_away_check = True
    # print(que)

print(que[0])