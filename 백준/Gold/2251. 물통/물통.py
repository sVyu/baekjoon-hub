from collections import deque

def pour(sub_water, target_container, add_water):
    min_val = min(sub_water, target_container-add_water)
    sub_water -= min_val
    add_water += min_val
    return sub_water, add_water

def check(a, b, c):
    tuple_abc = tuple([a, b, c])
    if tuple_abc not in pos_set:
        pos_set.add(tuple_abc)
        q.append(tuple_abc)

A, B, C = map(int, input().split())
q = deque([[0, 0, C]])
pos_set, ans_set = set({tuple([0, 0, C])}), set({C})
# print(pos_set, ans_set)

while q:
    a, b, c = q.popleft()

    if a == 0:
        ans_set.add(c)
    # print(q)

    if a != 0:
        tmp_a, tmp_b = pour(a, B, b)
        check(tmp_a, tmp_b, c)

        tmp_a, tmp_c = pour(a, C, c)
        check(tmp_a, b, tmp_c)

    if b != 0:
        tmp_b, tmp_a = pour(b, A, a)
        check(tmp_a, tmp_b, c)

        tmp_b, tmp_c = pour(b, C, c)
        check(a, tmp_b, tmp_c)

    if c != 0:
        tmp_c, tmp_a = pour(c, A, a)
        check(tmp_a, b, tmp_c)

        tmp_c, tmp_b = pour(c, B, b)
        check(a, tmp_b, tmp_c)

print(*sorted(ans_set))