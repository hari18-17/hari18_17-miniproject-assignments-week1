while(1):
    print("\nODD or EVEN / PRIME or NOT PRIME")

    n=int(input("Enter a number  "))

    if (n%2==0):
        print(f"{n} is EVEN number")
    else:
        print(f"{n} is ODD number")

    c=0
    if (n==0):
        print(f"{n} is neither prime nor composite")
    else:
        for i in range(1,int(n/2+1)):
            if (n%i==0):
                c+=1
        if (c==1):
            print(f"{n} is PRIME number")
        else:
            print(f"{n} is NOT A PRIME number")

    print("\nD0 you want to continue")
    b=input("Enter yes(Y) or no(N)")

    if (b.lower()=='y'):
        continue
    else:
        break 
