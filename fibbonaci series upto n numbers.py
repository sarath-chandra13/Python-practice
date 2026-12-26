def fibbonacci(n):
    if n<=0:
        return
    a,b=0,1
    def fib(n,a,b):
        if n==0:
            return
        print(a,end=" ")
        fib(n-1,b,a+b)
    fib(n,a,b)
                    
n=int(input("Enter number of terms"))
fibbonacci(n)        
