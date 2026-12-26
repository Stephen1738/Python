spent = int(input("Enter the charge: "))

if (spent < 100):
    print("Fee is: 0")
elif(spent < 500):
    print("Fee is: 7")
elif(spent < 1000):
    print("13")
elif(spent > 1000):
    charge = spent * 0.015
    print("Fee is:",charge)
elif(spent <= 0):
    print("Error")