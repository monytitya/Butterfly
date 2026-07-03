# Input data
movie_title = input("Enter movie title: ")
seat_type = input("Enter seat type (VIP or Normal): ")
ticket_qty = int(input("Enter ticket quantity: "))
ticket_price = float(input("Enter ticket price: "))
student_discount = int(input("Enter student discount (%): "))

# Calculate total price
total_price = ticket_price * ticket_qty

# Calculate discount amount
discount_amount = total_price * (student_discount / 100)

# Calculate final payment
final_payment = total_price - discount_amount

# Output
print("\n--- Movie Ticket Information ---")
print("Movie Title:", movie_title)
print("Seat Type:", seat_type)
print("Ticket Quantity:", ticket_qty)
print("Ticket Price:", ticket_price)
print("Total Price:", total_price)
print("Student Discount:", student_discount, "%")
print("Discount Amount:", discount_amount)
print("Final Payment:", final_payment)