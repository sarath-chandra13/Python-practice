num=[10,39,-9,100,60,89,69]
largest=num[0]
sec=0
for n in num:
    if n>largest:
        sec=largest
        largest=n
    elif n>sec and n!=largest:
        sec=n
print("Second Largest Number:",sec)
