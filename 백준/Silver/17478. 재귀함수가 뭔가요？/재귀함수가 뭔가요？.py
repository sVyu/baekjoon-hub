import sys
input = sys.stdin.readline

num = int(input())
count = 0

def recursion_func(count):
    print('{0}"재귀함수가 뭔가요?"'.format(count*'_'*4))
    if(count == num):
        print('{0}"재귀함수는 자기 자신을 호출하는 함수라네"'.format(count*'_'*4))
    else:
        print('''\
{0}"잘 들어보게. 옛날옛날 한 산 꼭대기에 이세상 모든 지식을 통달한 선인이 있었어.
{0}마을 사람들은 모두 그 선인에게 수많은 질문을 했고, 모두 지혜롭게 대답해 주었지.
{0}그의 답은 대부분 옳았다고 하네. 그런데 어느 날, 그 선인에게 한 선비가 찾아와서 물었어."'''.format(count*'_'*4))
        count += 1
        recursion_func(count)
        count -= 1
    print("{0}라고 답변하였지.".format(count*'_'*4))

print("어느 한 컴퓨터공학과 학생이 유명한 교수님을 찾아가 물었다.")
recursion_func(count)