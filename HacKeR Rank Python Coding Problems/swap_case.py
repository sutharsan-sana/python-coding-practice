def swap_case(s):
    swapped = []
    for i in s:

        if i.isupper():
            swapped.append(i.lower())

        elif i.islower():
            swapped.append(i.upper())

        else:
            swapped.append(i)

    return "".join(swapped)
print(swap_case("HackerRank.com presents 'Pythonist 2'."))

