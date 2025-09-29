num1 = int(input("Enter 1st number : "))
num2 = int(input("Enter 2nd number : "))
number = int(input("Enter a number : "))
def add(num1,num2):
    return num1+num2

def subtract(num1,num2):
    return num1-num2

def multiply(num1,num2):
    return num1*num2

def divide(num1,num2):
     if num2 == 0: 
         return "Error!"
         return num1/num2
      
def even_or_odd(number):
    if number % 2 == 0:
     print(number, "is even")
    else:
     print(number,"is odd")
   
def percentage(num1,num2):
   if num2 == 0:
      return "Error!"
   else:
      return (num1/num2)*100

while True:
        print("\nAvailable Operations:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (×)")
        print("4. Division (÷)")
        print("5. Check Even/Odd")
        print("6. Calculate Percentage")
        print("7. Exit")

        choice = input ("Enter your choice (1-7) :")
        if choice == '1':
            result = add(num1,num2)
            print("Sum = ", num1+num2)
        elif choice == '2':
         result = subtract(num1,num2)
         print("Difference = ", num1-num2)
        elif choice == '3':
          result = multiply(num1,num2)
          print("Product = ", num1*num2)
        elif choice == '4':
          result = divide(num1,num2)
          print("Result = ", num1/num2)
        elif choice == '5':
           result = even_or_odd(int(number))
           print(f"\n{result}")
        elif choice == '6':
           result = percentage(num1,num2)
           print("Percentage = ", (num1/num2)*100)
        elif choice =='7':
           print("Exit Calculator")
        else:
           print("Invalid")



