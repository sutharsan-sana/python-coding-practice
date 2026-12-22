n = int(input())
s = set(map(int, input().split()))
no_of_commands = int(input())
commands = [input().split() for _ in range(no_of_commands)]

for comd in commands :
    if comd[0] == 'remove':
        s.remove(int(comd[1]))
    elif comd[0] == 'discard':
        s.discard(int(comd[1]))
    elif comd[0] == 'pop':
        s.pop()
        
print(sum(s))