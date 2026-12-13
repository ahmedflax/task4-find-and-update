numbers = [10, 20, 30, 40, 50, 20, 60]
print(numbers.count(20))
if 100 in numbers:
    print("true")
else:
    print("false")


for i in range(len(numbers)):
    if numbers[i]==20:
        numbers[i]=200
        break
print(numbers)
        