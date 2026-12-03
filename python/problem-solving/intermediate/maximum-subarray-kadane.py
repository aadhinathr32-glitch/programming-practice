n = int(input("Enter the number of elements : "))
nums = list(map(int, input("Enter the numbers : ").split()))

current = nums[0]
best = nums[0]

for i in range(1, n):
    current = max(nums[i], current + nums[i])
    best = max(best, current)

print(best)
