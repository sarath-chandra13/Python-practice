try:
    file=open("number.txt","r")
    for line in file:
        try:
            num = float(line)
            print("Number:",num)
        except ValueError:
            print("Invalid Entry:",line.strip())
            file.close()
except FileNotFoundError:
    print("File Not Found")
