try:
    age = int(input("Enter your age: "))
        
    age = int(input("Enter your age: "))
    if type(age) == int:
        if age % 2 == 0:
            print("It is an even number!")
        else:
            print("It is an odd number!")

except ValueError as a:
    print("The exception is" , a)
