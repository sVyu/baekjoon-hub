# Q&A code
import sys

input = sys.stdin.readline


def sol():
    n = int(input())
    ary = list(map(int, input().split())) # ary 생성
    result = [-1] * n
    stack = []
    for i in range(n-1, -1, -1): # 역순으로 진행 / O(N)
        temp = ary[i]
    
        while stack and stack[-1] <= temp: # 스택에 원소 있고 현재 값보다 작을 때 그 값 소거
            stack.pop()

        if stack: # 현재 값보다 큰 수 찾았을 때
            result[i] = stack[-1] # 그 값을 현재 위치의 결과값으로

        stack.append(temp) # 현재 위치 값 스택에 추가

    print(" ".join(list(map(str, result))))

if __name__ == "__main__":
    sol()