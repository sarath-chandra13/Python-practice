def is_palindrome(n):
    rev=0
    temp=n
    while(n>0):
        num=n%10
        rev=rev*10+num
        n=n//10

    if temp==rev:
        return True
    
n=int(input("Enter a Number"))
if is_palindrome(n):
    print("Given Number is a Palindrome")
else:
    print("Given Number is not a Palindrome")
