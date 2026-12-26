sentence=input("Enter a sentence")
words=sentence.split()
fre={}
for word in words:
    if word in fre:
        fre[word]+=1
    else:
        fre[word]=1
print("Word Frequenciere:")
for word,count in fre.items():
    print(word,":",count)
