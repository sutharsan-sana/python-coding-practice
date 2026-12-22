n_eng_np = int(input())
n_eng_roll_no = set(map(int, input().split()))
n_frnch_np = int(input())
n_frnch_roll_no = set(map(int, input().split()))

join = n_eng_roll_no.difference(n_frnch_roll_no)

print(len(join))