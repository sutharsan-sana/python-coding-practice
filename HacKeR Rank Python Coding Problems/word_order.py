total_count = int(input())
counts = {}

for _ in range(total_count):
    word = input().strip()
    # word dictionary-la irundha pazhaya count + 1, illaati 0 + 1
    counts[word] = counts.get(word, 0) + 1
print(counts)
# Line 1: Total distinct words
print(len(counts))

# Line 2: Counts in order of appearance, separated by space
print(*counts.values())