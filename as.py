number=input("enter the number: ")
a=number.split()
b=list(map(int,a))

dicts={}
for i in b:
    if i in dicts:
        dicts[i]=+1
    else:
        dicts[i]=1
for key,value in dicts.items():
    print(key,value)

