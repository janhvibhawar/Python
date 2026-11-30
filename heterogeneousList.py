lst = ["Janhvi", 45, "Rahul", 90, "Amit", 20, 75]

numbers = [x for x in lst if isinstance(x, (int, float))]
names = [x for x in lst if isinstance(x, str)]

numbers.sort(reverse=True)

result = numbers + names

print(result) 