def split_and_join(line):
    strings = line.split(" ")
    strings = '-'.join(strings)
    return strings

if __name__ == '__main__':
    line = input()
    result = split_and_join(line)
    print(result)