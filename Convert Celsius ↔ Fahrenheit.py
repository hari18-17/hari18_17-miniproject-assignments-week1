def celsius_to_fahrenheit(celsius):

    fahrenheit=(celsius * 1.8)+32
    return fahrenheit

def fahrenheit_to_celsius(fahrenheit):

    celsius=(fahrenheit-32)/1.8
    return celsius

while(1):
    print("\n\n****Celsius ↔ Fahrenheit convertor****\n")
    print("""1.celsius to fahrenheit \n2.fahrenheit to celsius \n3.exit""")

    n=int(input("\nChoose option 1 or 2 or 3  "))

    if (n==1):
        
        c=float(input("Enter the celsius value  "))
        print("fahrenheit = ",celsius_to_fahrenheit(c))

    elif (n==2):

        f=float(input("Enter the fahrenheit value  "))
        print("celsius = ",fahrenheit_to_celsius(f))

    elif (n==3):
        
        print("exiting....")
        break

    else:

        print("enter the valid choice")


    print("\nDo you want to continue...")

    b=input("Enter yes(Y) or no(N)  ")
    if (b.lower()=='y'):
        continue
    else:
        break
