

"""""
def calculate(strs):
    upper=0
    lower=0
    for i in strs:
        if i.isupper():
            upper+=1
        elif i.islower():
            lower+=1
        else:
            print("error")
    return upper,lower

a=calculate("ThequickBrowFox")
print(a)
"""

def create():
    full={}
    name=input("enter your name")
    surname=input("enter your surname")
    initals=int(input("enter your initials Balance: "))
    print("Account Created")
    full["name"]=name
    full["surname"]=surname
    full["Balance"]=initals
    return full
a=create()
print(a)

def deposit(a):
    depo=int(input("enter your deposit: "))
    a["Balance"]+=depo
    return f"Current Balnce is {a['Balance']}"
deposita=deposit(a)
print(deposita)

def withdraw(a):
    withdraw=int(input("enter your withdrawal: "))
    if withdraw<a["Balance"]:
        a["Balance"]-=withdraw
    else:
        print("error")
    return f"Current Balance is {a['Balance']}"
withdrawa=withdraw(a)
print(withdrawa)

def showinfo(a):
    print(f"Name is{a     
    ['name']}")
    print(f"Current Balance is {a['Balance']}")
showinfo(a)
