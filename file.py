expenses=[]
while(True):
    print("expense tracker")
    print("1. add expense")
    print("view")
    print("total")
    print("exit")
    choice=int(input("enter your choice"))
    if choice==1:
        name=input("enter name:")
        amt=float(input("enter amt:"))
        expenses.append([name,amt])
        print("expenses added")
    elif choice==2:
        print("your expenses")
        for item in expenses:
            print(f"{item[0]}:{item[1]}")
    elif choice==3:
        total=0
        for item in expenses:
            total+=item[1]
        print("total expense rs",total)
    elif choice==4:
        print("thnku")
        break
    else:
        print("invalid")
