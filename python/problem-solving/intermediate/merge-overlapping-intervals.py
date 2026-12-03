n = int(input("Enter the number of intervals : "))
intervals = []

for i in range(n):
    start, end = map(int, input(f"Enter interval {i + 1} : ").split())
    intervals.append([start, end])

intervals.sort()
merged = []

for start, end in intervals:
    if not merged or start > merged[-1][1]:
        merged.append([start, end])
    else:
        merged[-1][1] = max(merged[-1][1], end)

for start, end in merged:
    print(start, end)
