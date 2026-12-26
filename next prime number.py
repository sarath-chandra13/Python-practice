n = int(input("Enter a number: "))
num = n + 1

if num < 2:
    num = 2

while num > 0:
    count = 0

    if num > 2 and num % 2 == 0:
        num += 1
        continue

    for i in range(2, num):
        if num % i == 0:
            count += 1
            break

    if count == 0:
        print('Next Prime Number =', num)
        break

    num += 1
