n = int(input("Enter the number of elements : "))
nums = list(map(int, input("Enter the numbers : ").split()))

subsets = [[]]

for x in nums:
    new_subsets = []
    for subset in subsets:
        new_subsets.append(subset + [x])
    subsets.extend(new_subsets)

for subset in subsets:
    print(*subset)
