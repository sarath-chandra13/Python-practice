def second_largest(num):
    largest=sec=float("-inf")
    for n in num:
        if n>largest:
            sec=largest
            largest=n
        elif n>sec and n!=largest:
            sec=n
    if sec==float("-inf"):
            return None
    return sec

print(second_largest([10, 85, 98, 85]))   # 85
print(second_largest([4, 9, 2, 7]))       # 7
print(second_largest([10, 10, 5]))        # 5
print(second_largest([-3, -8, -1]))       # -3
print(second_largest([6, 6, 6]))          # None
 
