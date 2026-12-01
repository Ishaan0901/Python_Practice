numbers = [2, 5, 2, 7, 5, 9, 7, 10]
duplicates=[]
for i in numbers:
    if numbers.count(i)>1 and i not in duplicates:
        duplicates.append(i)

print(duplicates)