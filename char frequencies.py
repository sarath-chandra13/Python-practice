def char_count(sentence):
    fre={}
    
    for letter in sentence:
        if letter in fre:
            fre[letter]+=1
        else:
            fre[letter]=1
   
    return fre
sentence=input("Enter a sentence")
print(char_count(sentence))
