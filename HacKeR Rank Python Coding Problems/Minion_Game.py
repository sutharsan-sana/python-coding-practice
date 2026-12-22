def minion_game(s):
    stuart_pts = 0
    kevin_pts = 0

    vowels = "AEIOU"

    for i in range(len(s)):

        if s[i] in vowels:
            kevin_pts += len(s) - i

        else:
            stuart_pts += len(s) - i

    if stuart_pts > kevin_pts:
        print("Stuart", stuart_pts)

    elif kevin_pts > stuart_pts:
        print("Kevin", kevin_pts)

    else:
        print("Draw")


minion_game("BANANA")