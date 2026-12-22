nums = [1,1,2]
def removeDuplicates(nums):
    seen = []
    for num in nums:
        if num not in seen:
            seen.append(num)
    return seen
print(removeDuplicates(nums))