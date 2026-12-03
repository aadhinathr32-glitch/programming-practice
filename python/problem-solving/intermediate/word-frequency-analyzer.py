text = input("Enter the text : ").lower()
words = text.split()

count = {}
for word in words:
    cleaned = word.strip(".,!?;:'\"()[]{}")
    if cleaned:
        count[cleaned] = count.get(cleaned, 0) + 1

if count:
    highest = max(count.values())
    for word in sorted(count):
        if count[word] == highest:
            print(word, highest)
else:
    print("No words found")
