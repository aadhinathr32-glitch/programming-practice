n = int(input("Enter the number of elements : "))
nums = list(map(int, input("Enter the numbers : ").split()))

values = set(nums)
best = 0

for x in values:
    if x - 1 not in values:
        current = x
        length = 1

        while current + 1 in values:
            current += 1
            length += 1

        best = max(best, length)

print(best)
