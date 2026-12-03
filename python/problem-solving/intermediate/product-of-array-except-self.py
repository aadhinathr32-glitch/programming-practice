n = int(input("Enter the number of elements : "))
nums = list(map(int, input("Enter the numbers : ").split()))

result = [1] * n
prefix = 1

for i in range(n):
    result[i] = prefix
    prefix *= nums[i]

suffix = 1
for i in range(n - 1, -1, -1):
    result[i] *= suffix
    suffix *= nums[i]

print(*result)
