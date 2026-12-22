n_eng_np = int(input())
n_eng_roll_no = list(map(int, input().split()))
n_frnch_np = int(input("enter the no: "))
n_frnch_roll_no = list(map(int, input().split()))

join = n_eng_roll_no.intersection(n_frnch_roll_no)

print(len(join))