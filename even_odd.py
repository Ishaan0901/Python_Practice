numbers = [12, 5, 7, 8, 10, 13, 17, 20]

even=[]
odd=[]

for i in numbers:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)

print(f'even--->{even}')
print(f'odd-->{odd}')