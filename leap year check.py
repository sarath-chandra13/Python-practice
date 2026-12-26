year=int(input("Enter a year"))
if year>=0:
    if year%4==0 and (year%100!=0 or year%400==0):
        print("Given year is a leap year")
else:
    print("Given Year is not a leap year")
