import sys

num_test_case = int(input())
ans_list = []

for _ in range(num_test_case):
    num_applicant = int(input())
    applicant_score_list = [list(map(int, sys.stdin.readline().split())) for _ in range(num_applicant)]
    # print(applicant_score_list)

    applicant_score_list.sort(key=lambda x:(x[0]))
    # print(applicant_score_list)

    count = 1
    col2_min = applicant_score_list[0][1]
    for i in range(1, len(applicant_score_list)):
        if(applicant_score_list[i][1] < col2_min):
            col2_min = applicant_score_list[i][1]
            count += 1
        else: continue # (applicant_score_list[i][1] > col2_min)
    
    print(count)