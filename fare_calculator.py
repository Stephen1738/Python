#read passenger name,trips and discount
#compute subtotal, discount amount and final fare
#print a receipt with 2dp
passenger_name = input("Enter your name: ")
trips = int(input("Enter number of trips: "))
discount = int(input("Enter discount: "))
fare = int(input("Enter fare: "))

subtotal = fare * trips
discount_amount = (discount/100) * subtotal
final_fare = subtotal - discount_amount

print("-" * 70)
print(" " * 35 + "Receipt" + " " * 35)
print("-" * 70)
print(f"Welcome to Dreamline Express {passenger_name}")
print(f"Your discount is ksh{discount_amount:.2f}")
print(f"Amount payable is Ksh{final_fare:.2f} ")
 
