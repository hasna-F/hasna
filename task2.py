# 1 .to check a number even or odd
# num=int(input("enter number: "))
# if num%2==0:
#      print(f"{num} is even")
# else:
#      print(f"{num} is odd ")
 
 
  #2  leapyear or not
# year=int(input("enter the year: "))
# if (year%4==0 and year%100!=0) or (year%400==0):
#       print(f"{year} is a leap year")
# else:
#       print(f"{year} is not leap year")
 
 
  #3 greatest among 3 numbers
# num1=int(input("enter number1: "))
# num2=int(input("enter number 2: "))
# num3=int(input(" enter number 3: "))
# if num1>num2 and num1>num3:
#       print(f"{num1} is greatest")
# elif num2>num1 and num2>num3:
#       print(f"{num2} is greatest")
# else:
#       print(f"{num3} is greatest")

 #5 quantity
# quantity=int(input("Enter the quantity : "))
# one_unit=100
# total_cost=quantity*one_unit
# if total_cost>1000:
#       discount=total_cost*.10
#       total_cost=total_cost-discount
# print(f"Total cost after discount is",{total_cost})
 
 
 #6 traingle
# side1=int(input("enter value of side1 :"))
# side2=int(input("enter value of side2 :"))
# side3=int(input("enter value of side3 :"))
# if side1==side2==side3:
#      print("It is an equilateral traingle")
# elif side1!=side2 ==side3:
#      print("It is an Isosceles traingle")
# else:
#      print("It is a Scalar traingle")
 
 
 # 7 operators
# num1=int(input("enter first number : "))
# num2=int(input("enter second number : "))
# operator=input("enter the operator(+,-,*,/): ")
# if operator=='+':
#      print("result" , num1+num2)
# elif operator == '-':
#      print("result" , num1-num2)
# elif operator== '*':
#      print("result" , num1*num2)
# elif operator=='/':
#      if num2!=0:
#          print("result" , num1/num2)
#      else:
#          print("cannot divide by zero")
# else:
#      print("Invalid operator")
 
 
#  #8 mark
# mark=int(input("enter the mark : "))
# if mark<25:
#      print("Grade F")
# elif 25<mark<45:
#      print("Grade E")
# elif 45<mark<50:
#      print("Grade D")
# elif 50<mark<60:
#      print("Grade C")
# elif 60<mark<80:
#      print("Grade B")
# elif mark>80:
#      print("Grade A")
# else:
#      print("enter valid mark")



  #9 city
# city=input("enter city(delhi,agra,jaipur) : ")
# city=city.lower()
# if city=="delhi":
#       print("Monument is Redfort")
# elif city=="agra":
#       print("Monument is Taj Mahal")
# elif city=="jaipur":
#       print("Monument is Jal Mahal")
# else:
#       print("Monument not found for the entered city:")




# #10
length=int(input("enter the length of rectangle: "))
breadth=int(input("enter the breadth of rectangle: "))
if length==breadth:
      print("It is a square")
else:
      print("Its not a square")