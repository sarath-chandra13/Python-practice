def is_prime(n):
    count=0
    if n>0:
        for i in range(2,n):
            if n%i==0:
                count+=1
                return False
        if (count==0):
            return True
    else:
        return False
n=int(input("Enter a number"))
print(is_prime(n))
print("Prime numbers from 1 to 100 are:")
for i in range(1,100):
    if is_prime(i):
        print(i)
