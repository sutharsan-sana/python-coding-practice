n_eng_papers =  int(input())
n_eng_roll_no = set(map(int,input().split()))

n_frch_papers = int(input())
n_frch_roll_no = set(map(int,input().split()))

total_count = n_eng_roll_no.union(n_frch_roll_no)

print(len(total_count))
