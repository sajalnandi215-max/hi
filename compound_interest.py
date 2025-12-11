print("Enter the required parameters:")
p=float(input("Enter the primary amount:"))
r=float(input("Enter the rate of interest:"))
t=float(input("Enter the time of interest(year):"))
Amount=p*((1+(r/100))**t)
CI=Amount-p
print("So the compound interest is:",CI)
