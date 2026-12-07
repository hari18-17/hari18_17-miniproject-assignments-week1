while(1):
    s=input("\nEnter the student name ")
    n=int(input("Enter the no of subjects "))
    marks=[]
    sum1=0
    print("\nEnter the subject marks")

    for i in range(n):
        print(f"Enter subject {i+1} mark")
        a=int(input())
        marks.append(a)
        sum1+=a

    avg=sum1/n
    grade=""

    if (avg>=90):
        grade="O"
    elif (avg>=80):
        grade="A+"
    elif (avg>=70):
        grade="A"
    elif (avg>=60):
        grade="B+"
    elif (avg>=50):
        grade="B"
    elif (avg>=45):
        grade="C"
    elif (avg>=40):
        grade="D"
    else:
        grade="Fail"

    print("\nSTUDENT NAME : ",s.upper())
    print("AVERAGE : ",avg)
    print("GRADE : ",grade)
    print("\nDo you want to continue")
    b=input("Enter yes(Y) or no(N)  ")
    if(b.lower()=='y'):
        continue
    else:
        break

    
