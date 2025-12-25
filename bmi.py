weight=float(input("Enter your weight in kilograms"))
height=float(input("Enter your height in meters"))
bmi=weight/(height**2)
print("your Bmi is ",bmi)
if bmi<18.5:
    print("you are underweight")
elif bmi<24.9:
    print("you have a normal weight")
elif bmi<29.9:
    print("you are overweight")
elif bmi<34.9:
    print("you are obese")
else:
    print("you are extremely obese")