def move(str):
    count=str.count("-")
    newstr=str.replace("-","")
    s1="-"*count+newstr
    return s1
str = input("enter string : ")
print(str)
print(move(str))
