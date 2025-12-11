print("Enter the value of each sides of the triangle:")
a=float(input("enter the side 1:"))
b=float(input("enter the side 2:"))
c=float(input("enter the side 3:"))
s=(a+b+c)/2
A=(s*(s-a)*(s-b)*(s-c))**(0.5)
print(f"The area of the triangle is:{A}")