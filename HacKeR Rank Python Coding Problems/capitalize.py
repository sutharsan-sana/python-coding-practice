def solve(s):

    capitalized_name = []
    at_word_start = True

    for i in s:

        if i == " ":
            capitalized_name.append(i)
            at_word_start = True

        elif at_word_start:

            if i.islower():
                capitalized_name.append(i.upper())
            else:
                capitalized_name.append(i)

            at_word_start = False

        else:
            capitalized_name.append(i.lower())

    return "".join(capitalized_name)


print(solve("chRIs ALAN"))